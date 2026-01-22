import curses
import time

OBJETIVO = 100
TIEMPO = 10

def juego(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.clear()

    clicks = 0
    start_time = None

    stdscr.addstr(1, 2, "Minijuego de la BARRA ESPACIADORA")
    stdscr.addstr(3, 2, "Pulsa ESPACIO para empezar")
    stdscr.refresh()

    while True:
        key = stdscr.getch()
        if key == ord(" "):
            start_time = time.time()
            break

    while True:
        elapsed = time.time() - start_time
        remaining = max(0, TIEMPO - int(elapsed))

        stdscr.clear()
        stdscr.addstr(1, 2, "¡DALE AL ESPACIO!")
        stdscr.addstr(3, 2, f"Clicks: {clicks}/{OBJETIVO}")
        stdscr.addstr(4, 2, f"Tiempo restante: {remaining}s")
        stdscr.refresh()

        if elapsed >= TIEMPO or clicks >= OBJETIVO:
            break

        key = stdscr.getch()
        if key == ord(" "):
            clicks += 1
            time.sleep(0.02)

    stdscr.clear()
    if clicks >= OBJETIVO:
        stdscr.addstr(3, 2, "GANASTE. Dedos legendarios.")
    else:
        stdscr.addstr(3, 2, f"PERDISTE. Solo {clicks} espacios.")
    stdscr.addstr(5, 2, "Pulsa cualquier tecla para salir")
    stdscr.refresh()
    stdscr.getch()

curses.wrapper(juego)
