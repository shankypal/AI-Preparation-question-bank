import sqlite3
from contextlib import closing

def credit(db, account, key, cents):
    if type(cents) is not int or cents <= 0:
        raise ValueError("amount")
    with db:
        insert = db.execute("INSERT INTO ops VALUES(?,?,?) ON CONFLICT(account,k) DO NOTHING",
                            (account,key,cents))
        if insert.rowcount:
            cur = db.execute("UPDATE balances SET amount=amount+? WHERE account=?",
                             (cents,account))
            if cur.rowcount != 1:
                raise LookupError("account")
        else:
            old = db.execute("SELECT cents FROM ops WHERE account=? AND k=?",
                             (account,key)).fetchone()[0]
            if old != cents:
                raise ValueError("conflicting operation")

with closing(sqlite3.connect(":memory:",autocommit=False)) as db:
    db.execute("CREATE TABLE ops(account TEXT,k TEXT,cents INT,PRIMARY KEY(account,k))")
    db.execute("CREATE TABLE balances(account TEXT PRIMARY KEY,amount INT)")
    db.execute("INSERT INTO balances VALUES('north:1',0)")
    db.commit()
    for _ in range(2):
        credit(db,"north:1","K",25)
    print(db.execute("SELECT amount FROM balances").fetchone()[0])
