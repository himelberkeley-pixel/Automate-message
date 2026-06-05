import pyautogui
import time
while True:
    time.sleep(0.5)
    pyautogui.typewrite("Hello!")
    time.sleep(1)
    pyautogui.press("enter")