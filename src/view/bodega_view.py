# src/view/bodega_view.py
from __future__ import annotations
import tkinter as tk
from tkinter import ttk, messagebox

from src.controller.bodega_controller import BodegaController, EstrategiaBusqueda


class BodegaView:
    def __init__(self, controller: BodegaController) -> None:
        self.controller = controller

        self.root = tk.Tk()
        self.root.title("Simulador de Bodega - Puerto de Buenaventura")
        self.root.geometry("1100x700")

        # -------- Panel superior (control) --------
        frame_top = ttk.LabelFrame(self.root, text="Panel de Control")
        frame_top.pack(fill="x", padx=8, pady=6)

        ttk.Label(frame_top, text="Codigo (4 digitos):").grid(row=0, column=0, padx=6, pady=6)
        self.codigo_var = tk.StringVar()
        ttk.Entry(frame_top, textvariable=self.codigo_var, width=10).grid(row=0, column=1, padx=4)

        ttk.Button(frame_top, text="Almacenar", command=self._on_almacenar).grid(row=0, column=2, padx=4)
        ttk.Button(frame_top, text="Retirar",   command=self._on_retirar).grid(row=0, column=3, padx=4)
        ttk.Button(frame_top, text="Buscar",    command=self._on_buscar).grid(row=0, column=4, padx=4)

        # Estrategia
        ttk.Label(frame_top, text="Estrategia:").grid(row=0, column=5, padx=10)
        self.estrategia_var = tk.StringVar(value="hash")
        for i, (txt, val) in enumerate([("Hash", "hash"), ("Sec", "secuencial"), ("Rand", "aleatoria")]):
            ttk.Radiobutton(
                frame_top, text=txt, value=val, variable=self.estrategia_var, command=self._on_estrategia
            ).grid(row=0, column=6 + i, padx=2)

        # Llenado aleatorio
        ttk.Label(frame_top, text="Llenado Aleatorio (%):").grid(row=1, column=0, padx=6, pady=6, sticky="e")
        self.porc_var = tk.StringVar(value="60")
        ttk.Entry(frame_top, textvariable=self.porc_var, width=6).grid(row=1, column=1, padx=4, sticky="w")
        ttk.Button(frame_top, text="Llenar", command=self._on_llenar_aleatorio).grid(row=1, column=2, padx=4)
        ttk.Button(frame_top, text="Limpiar Bodega", command=self._on_limpiar).grid(row=1, column=3, padx=4)

        # -------- Estadísticas --------
        frame_stats = ttk.LabelFrame(self.root, text="Estadísticas en Tiempo Real")
        frame_stats.pack(fill="x", padx=8, pady=6)
        self.lbl_stats = ttk.Label(frame_stats, text="—")
        self.lbl_stats.pack(anchor="w", padx=8, pady=6)

        # -------- Zona central: Estado y laterales --------
        frame_center = ttk.Frame(self.root)
        frame_center.pack(fill="both", expand=True, padx=8, pady=6)

        frame_estado = ttk.LabelFrame(frame_center, text="Estado de la Bodega")
        frame_estado.pack(side="left", fill="both", expand=True, padx=(0, 6))

        self.txt_estado = tk.Text(frame_estado, wrap="none")
        self.txt_estado.pack(fill="both", expand=True, padx=6, pady=6)

        frame_right = ttk.Frame(frame_center)
        frame_right.pack(side="left", fill="both")

        frame_metricas = ttk.LabelFrame(frame_right, text="Métricas Avanzadas")
        frame_metricas.pack(fill="both", expand=True)
        self.txt_metricas = tk.Text(frame_metricas, height=10, wrap="word")
        self.txt_metricas.pack(fill="both", expand=True, padx=6, pady=6)

        frame_hist = ttk.LabelFrame(frame_right, text="Historial de Operaciones")
        frame_hist.pack(fill="both", expand=True, pady=(6, 0))
        self.txt_hist = tk.Text(frame_hist, height=10, wrap="word")
        self.txt_hist.pack(fill="both", expand=True, padx=6, pady=6)

        self._refresh_all(initial=True)

    # ------------------------ acciones ------------------------
    def _on_estrategia(self):
        val = self.estrategia_var.get()
        mapping = {
            "hash": EstrategiaBusqueda.HASH,
            "secuencial": EstrategiaBusqueda.SECUENCIAL,
            "aleatoria": EstrategiaBusqueda.ALEATORIA,
        }
        self.controller.set_estrategia(mapping[val])
        self._log(f"Estrategia = {val}")
        self._refresh_all()

    def _on_almacenar(self):
        code = self._read_code()
        if not code:
            return
        ok = self.controller.almacenar(code)
        self._log("Almacenar " + code + (" -> OK" if ok else " -> SIN ESPACIO"))
        if not ok:
            messagebox.showwarning("Bodega llena", "No hay espacio disponible.")
        self._refresh_all()

    def _on_retirar(self):
        code = self._read_code()
        if not code:
            return
        obj = self.controller.retirar(code)
        self._log("Retirar " + code + (" -> OK" if obj else " -> NO ENCONTRADO"))
        if obj is None:
            messagebox.showinfo("Retirar", "No se encontró el código.")
        self._refresh_all()

    def _on_buscar(self):
        code = self._read_code()
        if not code:
            return
        pos = self.controller.buscar(code)
        if pos:
            self._log(f"Buscar {code} -> (col={pos[0]}, nivel={pos[1]})")
            messagebox.showinfo("Buscar", f"Encontrado en columna {pos[0]}, nivel {pos[1]}")
        else:
            self._log(f"Buscar {code} -> NO ENCONTRADO")
            messagebox.showinfo("Buscar", "No encontrado")
        self._refresh_all()

    def _on_llenar_aleatorio(self):
        try:
            porc = float(self.porc_var.get())
        except ValueError:
            messagebox.showerror("Error", "Ingresa un porcentaje valido (0..100)")
            return
        agregados = self.controller.llenar_aleatorio_porcentaje(porc)
        self._log(f"Llenado aleatorio hasta {porc:.1f}% -> agregados {agregados}")
        self._refresh_all()

    def _on_limpiar(self):
        self.controller.limpiar()
        self._log("Limpiar bodega")
        self._refresh_all()

    # ------------------------ util UI ------------------------
    def _read_code(self) -> str:
        code = self.codigo_var.get().strip()
        if not (len(code) == 4 and code.isdigit()):
            messagebox.showerror("Codigo invalido", "Debe ser de 4 digitos (0000..9999).")
            return ""
        return code

    def _log(self, msg: str):
        self.txt_hist.insert("end", msg + "\n")
        self.txt_hist.see("end")

    def _refresh_all(self, initial: bool = False):
        # stats
        s = self.controller.stats()
        self.lbl_stats.config(
            text=(
                f"Capacidad: {s['capacidad_total']} | Ocupados: {s['contenedores_totales']} "
                f"({s['ocupacion_porcentaje']:.1f}%) | Cols Llenas: {s['columnas_llenas']} | "
                f"Parciales: {s['columnas_parciales']} | Vacías: {s['columnas_vacias']} | "
                f"Ops: {s['operaciones']}"
            )
        )

        # estado de bodega como rejilla (top visual)
        lines = []
        # Construimos una matriz de altura x ancho con "--" vacíos
        grid = [["  " for _ in range(s["ancho"])] for _ in range(s["altura"])]
        for col, nivel, code in self.controller.listar():
            if 0 <= nivel < s["altura"]:
                grid[nivel][col] = code
        # imprimir de tope a fondo para que se vea como columnas apiladas
        for nivel in reversed(range(s["altura"])):
            fila = " | ".join(grid[nivel])
            lines.append(f"[{nivel:02d}] {fila}")
        header = "     " + "   ".join(f"C{c:02d}" for c in range(s["ancho"]))
        self.txt_estado.delete("1.0", "end")
        self.txt_estado.insert("end", header + "\n")
        self.txt_estado.insert("end", "\n".join(lines) + "\n")

        # métricas “extra”
        self.txt_metricas.delete("1.0", "end")
        self.txt_metricas.insert(
            "end",
            "Consejos:\n- Hash = O(1) promedio para localizar por código.\n"
            "- Secuencial/Aleatoria = O(w*h), difiere el orden de visita.\n"
            "- Llenado aleatorio genera códigos únicos de 4 dígitos.\n",
        )

    def run(self) -> None:
        self.root.mainloop()
