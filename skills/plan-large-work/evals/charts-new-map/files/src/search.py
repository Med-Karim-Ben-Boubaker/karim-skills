def search(db, q):
    return db.execute("select * from products where name like ?", (f'%{q}%',)).fetchall()
