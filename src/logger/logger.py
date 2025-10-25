import sqlite3
from datetime import datetime

class Logger:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        self.conn.execute("CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY, level TEXT, message TEXT, timestamp TEXT)")

    def log(self, level, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.conn.execute("INSERT INTO logs (level, message, timestamp) VALUES (?, ?, ?)", (level, message, timestamp))
        self.conn.commit()

    def info(self, message):
        self.log("INFO", message)

    def error(self, message):
        self.log("ERROR", message)
