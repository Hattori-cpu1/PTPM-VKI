import sqlite3

class DatabaseRepository:
    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row  # Возвращаем данные как словари
        self.cursor = self.conn.cursor()
        self._create_table()

    def _create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL CHECK(length(name) <= 256),
                message TEXT NOT NULL CHECK(length(message) <= 8096)
            )
        """)
        self.conn.commit()

    def add(self, comment_id: int, username: str, message: str) -> bool:
        if not isinstance(comment_id, int) or not isinstance(username, str) or not isinstance(message, str):
            raise TypeError("Неверные типы данных")
        if len(username) > 256:
            raise ValueError("Имя длиннее 256 символов")
        if len(message) > 8096:
            raise ValueError("Сообщение длиннее 8096 символов")

        try:
            self.cursor.execute(
                "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
                (comment_id, username, message)
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False  # Если ID уже существует

    def get_by_id(self, comment_id: int):
        self.cursor.execute("SELECT id, name, message FROM comments WHERE id = ?", (comment_id,))
        row = self.cursor.fetchone()
        return dict(row) if row else None

    def get_by_name(self, username: str):
        self.cursor.execute("SELECT id, name, message FROM comments WHERE name = ?", (username,))
        return [dict(row) for row in self.cursor.fetchall()]

    def update(self, comment_id: int, new_message: str) -> bool:
        if len(new_message) > 8096:
            raise ValueError("Сообщение длиннее 8096 символов")
        self.cursor.execute("UPDATE comments SET message = ? WHERE id = ?", (new_message, comment_id))
        self.conn.commit()
        return self.cursor.rowcount > 0

    def delete(self, comment_id: int) -> bool:
        self.cursor.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0