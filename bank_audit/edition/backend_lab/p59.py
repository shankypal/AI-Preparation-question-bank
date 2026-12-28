import sqlite3
from contextlib import closing

def status(db, tenant, order):
    row = db.execute("SELECT state FROM orders WHERE tenant=? AND id=?",
                     (tenant,order)).fetchone()
    return row[0] if row else "unavailable"

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE orders(tenant TEXT,id INT,state TEXT,PRIMARY KEY(tenant,id))")
    db.executemany("INSERT INTO orders VALUES(?,?,?)",
                   [("north",7,"ready"),("south",7,"held")])
    print(status(db,"north",7))
