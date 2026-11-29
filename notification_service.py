class NotificationService:
    def __init__(self, conn):
        self.conn = conn

    def create(self, user_id: int, type: str, message: str,
               related_entity_id: int = None, created_at: str = None) -> None:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO notifications (user_id, type, message, related_entity_id, status, created_at) "
            "VALUES (?, ?, ?, ?, 'UNREAD', ?)",
            (user_id, type, message, related_entity_id, created_at),
        )
        self.conn.commit()