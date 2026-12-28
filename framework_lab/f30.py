import os, numpy as np, psycopg
from pgvector.psycopg import register_vector

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    register_vector(conn)
    conn.execute("CREATE TEMP TABLE docs (id int, org text, emb vector(2))")
    conn.execute("INSERT INTO docs VALUES (1, 'A', '[1,0]')")
    sql = "SELECT id FROM docs WHERE org=%s ORDER BY emb <=> %s LIMIT 3"
    print(conn.execute(sql, ("A", np.array([1.,0.], dtype=np.float32))).fetchall())
