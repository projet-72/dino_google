import time
import pyautogui

time.sleep(5)

def verifier_pixel():
    x, y = pyautogui.position()
    couleur = pyautogui.pixel(x=x, y=y)
    if couleur == (83, 83, 83):
        pyautogui.press('space')

while True:
    verifier_pixel()

