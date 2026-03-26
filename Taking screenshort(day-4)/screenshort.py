import pyautogui
import time

from pyscreeze import screenshot

print("The screenshort will be taken in 5 seconds")
time.sleep(5)

screenshot = pyautogui.screenshot()
screenshot.save("screenshots\onescreenshot.png")

print(("The screenshot has been saved"))