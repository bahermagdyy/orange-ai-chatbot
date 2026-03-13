import sqlite3

def connect():
    return sqlite3.connect("inventory.db")

def setup():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Vendors (
        id INTEGER PRIMARY KEY,
        name TEXT
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Locations (
        id INTEGER PRIMARY KEY,
        name TEXT
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Assets (
        id INTEGER PRIMARY KEY,
        name TEXT,
        status TEXT,
        vendor_id INTEGER,
        location_id INTEGER
    );
    """)

    # Sample Data
    cursor.execute("INSERT INTO Vendors (name) VALUES ('Dell')")
    cursor.execute("INSERT INTO Vendors (name) VALUES ('HP')")

    cursor.execute("INSERT INTO Locations (name) VALUES ('Cairo')")
    cursor.execute("INSERT INTO Locations (name) VALUES ('Alex')")

    cursor.execute("INSERT INTO Assets (name,status,vendor_id,location_id) VALUES ('Laptop 1','Active',1,1)")
    cursor.execute("INSERT INTO Assets (name,status,vendor_id,location_id) VALUES ('Printer 1','Retired',2,2)")

    conn.commit()
    conn.close()
