from __future__ import annotations
from datetime import date

class Notification:
    STATUS_UNREAD = "UNREAD"
    STATUS_READ = "READ"
    STATUS_ACTIONED = "ACTIONED"

    def __init__(self, id: int, user_id: int, type: str, message: str, related_entity_id: int,
                 status: str = STATUS_UNREAD, created_at: date = None):
        self.id = id
        self.user_id = user_id
        self.type = type
        self.message = message
        self.related_entity_id = related_entity_id
        self.status = status
        self.created_at = created_at

    def send(self) -> None:
        # CLI app: sending a notification might be just print or adding to notification inbox
        pass

    def mark_as_read(self) -> None:
        self.status = Notification.STATUS_READ
