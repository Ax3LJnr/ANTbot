import time
import win32gui
import win32api
import win32con
import pydirectinput

# Quitamos el retraso por defecto de pydirectinput para máxima velocidad
pydirectinput.PAUSE = 0

class WinInput:
    def __init__(self, window_title="The Ants", use_bg=True):
        """
        window_title: Parte del título de la ventana del juego.
        use_bg: True = clics por API de Windows (sin mover el mouse).
                False = teletransporte de mouse físico con pydirectinput.
        """
        self.window_title = window_title
        self.use_bg = use_bg
        self.hwnd = self._find_window()

    def _find_window(self):
        found = []
        def enum_handler(hwnd, _):
            if win32gui.IsWindowVisible(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if self.window_title.lower() in title.lower():
                    found.append(hwnd)
        win32gui.EnumWindows(enum_handler, None)
        if not found:
            raise RuntimeError(f"No se encontró ninguna ventana con '{self.window_title}' en el título.")
        return found[0]

    def _make_lparam(self, x, y):
        return win32api.MAKELONG(int(x), int(y))

    def click(self, x, y, delay=0.05):
        """Clic individual instantáneo en coordenadas relativas a la ventana."""
        if self.use_bg:
            lparam = self._make_lparam(x, y)
            win32api.PostMessage(self.hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lparam)
            win32api.PostMessage(self.hwnd, win32con.WM_LBUTTONUP, 0, lparam)
        else:
            # Convertir coordenadas relativas de la ventana a absolutas de pantalla
            sx, sy = win32gui.ClientToScreen(self.hwnd, (int(x), int(y)))
            pydirectinput.click(sx, sy)
        if delay > 0:
            time.sleep(delay)

    def burst_click(self, x, y, count=25, interval=0.03):
        """Ráfaga de clics (ideal para las 25 donaciones de alianza)."""
        for _ in range(count):
            self.click(x, y, delay=interval)

    def drag(self, x1, y1, x2, y2, duration=0.15):
        """Arrastre rápido (ideal para scroll en tareas o arrastrar la hormiga al '+')."""
        if self.use_bg:
            steps = max(5, int(duration / 0.015))
            l_start = self._make_lparam(x1, y1)
            win32api.PostMessage(self.hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, l_start)
            for i in range(1, steps + 1):
                cx = int(x1 + (x2 - x1) * (i / steps))
                cy = int(y1 + (y2 - y1) * (i / steps))
                win32api.PostMessage(self.hwnd, win32con.WM_MOUSEMOVE, win32con.MK_LBUTTON, self._make_lparam(cx, cy))
                time.sleep(duration / steps)
            l_end = self._make_lparam(x2, y2)
            win32api.PostMessage(self.hwnd, win32con.WM_LBUTTONUP, 0, l_end)
        else:
            sx1, sy1 = win32gui.ClientToScreen(self.hwnd, (int(x1), int(y1)))
            sx2, sy2 = win32gui.ClientToScreen(self.hwnd, (int(x2), int(y2)))
            pydirectinput.moveTo(sx1, sy1)
            pydirectinput.mouseDown()
            time.sleep(0.05)
            pydirectinput.moveTo(sx2, sy2, duration=duration)
            pydirectinput.mouseUp()