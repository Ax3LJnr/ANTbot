import time
import win32gui
import keyboard

WINDOW_TITLE = "The Ants"

def find_window(title_part):
    found = []
    def enum_handler(hwnd, _):
        if win32gui.IsWindowVisible(hwnd) and title_part.lower() in win32gui.GetWindowText(hwnd).lower():
            found.append(hwnd)
    win32gui.EnumWindows(enum_handler, None)
    return found[0] if found else None

def main():
    hwnd = find_window(WINDOW_TITLE)
    if not hwnd:
        print(f"Abre el juego primero. No encontré ventana con '{WINDOW_TITLE}'.")
        return

    print(f"Ventana detectada: '{win32gui.GetWindowText(hwnd)}'")
    print("Pon el mouse sobre un botón y presiona [C] para capturar coordenada.")
    print("Presiona [ESC] para salir.\n")

    while True:
        if keyboard.is_pressed("esc"):
            break
        if keyboard.is_pressed("c"):
            abs_x, abs_y = win32gui.GetCursorPos()
            rel_x, rel_y = win32gui.ScreenToClient(hwnd, (abs_x, abs_y))
            print(f'"nombre_boton": [{rel_x}, {rel_y}],')
            time.sleep(0.3) # Evita capturar varias veces seguidas
        time.sleep(0.05)

if __name__ == "__main__":
    main()