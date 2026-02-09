import threading
import sqlite3

connections = []

def handle_request(data):
    conn = sqlite3.connect("app.db")
    connections.append(conn)  # connection leak
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {data['id']}")  # SQL injection
    return cursor.fetchall()

cache = {}
def store_cache(key, value):
    cache[key] = value  # unbounded memory

counter = 0
def increment():
    global counter
    counter += 1  # race condition