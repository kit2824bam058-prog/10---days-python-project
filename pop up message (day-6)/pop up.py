#Day - 6

from plyer import notification
import time

print("Desktop notification Progeram")

time.sleep(5)

notification.notify(

    title = "Reminder",
    message = "Time to take a break and drink water ",
    timeout = 10
)

print("Notification sent succesfully ....")