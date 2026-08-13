# event_bus.py
# A tiny “radio station” for your app:
# - Network thread EMITS signals here (broadcast).
# - GUI widgets CONNECT to signals (subscribe) and react safely on the GUI thread.

from PyQt5.QtCore import QObject, pyqtSignal


class EventBus(QObject):
    # ---- server → client push events (payloads are plain dicts) ----
    booking_updated = pyqtSignal(dict)   # { event:"BookingUpdated", booking_id, status, ... }
    chat_message    = pyqtSignal(dict)   # { event:"ChatMessage", thread_id, from_email, body, ... }

    # ---- connection & misc helpers ----
    connection_lost= pyqtSignal(str)   # reason text
    connection_restored = pyqtSignal(str)   # info text
    #xp_updated= pyqtSignal(int)   # new XP balance (optional, if you broadcast it)
    notify= pyqtSignal(str)   # simple toast/info to UI

event_bus = EventBus()
    