import cv2
import numpy as np
import mss
import win32gui

class Vision:
    def __init__(self, hwnd):
        self.hwnd = hwnd
        self.sct = mss.mss()

    def _get_client_region(self):
        left, top, right, bottom = win32gui.GetClientRect(self.hwnd)
        sx, sy = win32gui.ClientToScreen(self.hwnd, (left, top))
        return {"left": sx, "top": sy, "width": right - left, "height": bottom - top}

    def find_image(self, template_path, threshold=0.8):
        """
        Busca una imagen dentro de la ventana del juego.
        Retorna (x, y) relativo a la ventana si la encuentra, o None.
        """
        region = self._get_client_region()
        screenshot = np.array(self.sct.grab(region))
        gray_screen = cv2.cvtColor(screenshot, cv2.COLOR_BGRA2GRAY)

        template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
        if template is None:
            return None

        res = cv2.matchTemplate(gray_screen, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)

        if max_val >= threshold:
            h, w = template.shape
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return (center_x, center_y)
        return None