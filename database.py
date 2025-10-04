import sqlite3

class Database():

    def __init__(self):
        self.conn = sqlite3.connect("task.dp")
        c = self.conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                completed INTEGER DEFAULT 0
            )''')
        self.conn.commit()

    def getConn(self):
        return self.conn

    