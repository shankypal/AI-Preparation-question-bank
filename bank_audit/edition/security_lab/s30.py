import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:", autocommit=False)) as db:
    with db:
        db.execute("CREATE TABLE actions (id TEXT PRIMARY KEY)")
        db.execute("CREATE TABLE outbox (event TEXT PRIMARY KEY, action TEXT)")
    def commit(action, event):
        with db:
            db.execute("INSERT INTO actions VALUES (?)", (action,))
            db.execute("INSERT INTO outbox VALUES (?,?)", (event, action))
    commit("a1","e1")
    try:
        commit("a2","e1")
    except sqlite3.IntegrityError:
        pass
    assert db.execute("SELECT id FROM actions").fetchall() == [("a1",)]
