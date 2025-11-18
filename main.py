# main.py
from __future__ import annotations
import sys

# --- Config de ejecución rápida (ajusta si cambias dimensiones) ---
ANCHO_DEFAULT = 5
ALTURA_DEFAULT = 3

def _run_gui(ancho: int, altura: int) -> None:
    """
    Intenta levantar la GUI de tkinter si la vista existe.
    Debe haber un BodegaView(bodega_controller).
    """
    from src.model.bodega import Bodega
    from src.controller.bodega_controller import BodegaController, EstrategiaBusqueda

    # Intentar importar la vista
    try:
        from src.view.bodega_view import BodegaView
    except Exception as e:
        raise RuntimeError(
            "No se pudo cargar la vista GUI (src/view/bodega_view.py). "
            "Se usará la CLI automática.\nDetalle: " + repr(e)
        )

    bodega = Bodega(ancho=ancho, altura=altura)
    controller = BodegaController(bodega)
    controller.set_estrategia(EstrategiaBusqueda.HASH)

    app = BodegaView(controller)  # se asume tu View recibe el controller
    app.run()                     # se asume tu View expone run()

def _run_cli(ancho: int, altura: int) -> None:
    """
    CLI mínima por si la GUI no está disponible.
    Permite probar almacenar/buscar/retirar y cambiar estrategia.
    """
    from src.model.bodega import Bodega
    from src.controller.bodega_controller import BodegaController, EstrategiaBusqueda

    print("\n=== Simulador de Bodega (CLI fallback) ===")
    print(f"Dimensiones: ancho={ancho}, altura={altura}")
    print("Comandos: add <codigo> | find <codigo> | take <codigo> | strat <hash|seq|rand> | stats | quit")
    bodega = Bodega(ancho=ancho, altura=altura)
    controller = BodegaController(bodega)

    while True:
        try:
            cmd = input("> ").strip().split()
        except (EOFError, KeyboardInterrupt):
            print("\nSaliendo...")
            break

        if not cmd:
            continue

        op = cmd[0].lower()
        if op in ("quit", "exit", "q"):
            break

        if op == "add" and len(cmd) == 2:
            ok = controller.almacenar(cmd[1])
            print("OK" if ok else "SIN ESPACIO")
        elif op == "find" and len(cmd) == 2:
            pos = controller.buscar(cmd[1])
            print("ENCONTRADO en (col,nivel):", pos) if pos else print("NO ENCONTRADO")
        elif op == "take" and len(cmd) == 2:
            x = controller.retirar(cmd[1])
            print("RETIRADO", x.codigo if x else "NO ENCONTRADO")
        elif op == "strat" and len(cmd) == 2:
            val = cmd[1].lower()
            if val in ("hash", "h"):
                controller.set_estrategia(EstrategiaBusqueda.HASH)
            elif val in ("seq", "secuencial", "s"):
                controller.set_estrategia(EstrategiaBusqueda.SECUENCIAL)
            elif val in ("rand", "aleatoria", "r"):
                controller.set_estrategia(EstrategiaBusqueda.ALEATORIA)
            else:
                print("Estrategia invalida. Usa: hash | seq | rand")
                continue
            print("Estrategia cambiada a:", controller.estrategia.value)
        elif op == "stats":
            print(controller.stats())
        else:
            print("Uso: add <codigo> | find <codigo> | take <codigo> | strat <hash|seq|rand> | stats | quit")

def main() -> None:
    ancho = ANCHO_DEFAULT
    altura = ALTURA_DEFAULT
    # 1) intentar GUI; si falla, usar CLI
    try:
        _run_gui(ancho, altura)
    except Exception as e:
        print("[INFO] GUI no disponible -> usando CLI. Detalle:", e)
        _run_cli(ancho, altura)

if __name__ == "__main__":
    main()
