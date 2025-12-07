import sqlite3

DB = "database.db"

def connect():
    return sqlite3.connect(DB)

def init_db():
    db = connect()
    cur = db.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price INTEGER,
            stock INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            items TEXT,
            total INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    db.commit()
    db.close()


# Produk
def add_product(name, price, stock):
    db = connect()
    db.execute("INSERT INTO products (name, price, stock) VALUES (?,?,?)",
               (name, price, stock))
    db.commit()
    db.close()

def get_products():
    db = connect()
    rows = db.execute("SELECT * FROM products").fetchall()
    db.close()
    return rows

def search_products(q):
    db = connect()
    rows = db.execute("SELECT * FROM products WHERE name LIKE ?", (f"%{q}%",)).fetchall()
    db.close()
    return rows

# Pesanan
def add_order(items, total):
    db = connect()
    db.execute("INSERT INTO orders (items, total) VALUES (?,?)", (items, total))
    db.commit()
    db.close()

def get_orders():
    db = connect()
    rows = db.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    db.close()
    return rows