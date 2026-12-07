import sqlite3

DB_NAME = "watchlist.db"


def get_connection():
    """Open and return a connection to the SQLite database file."""
    return sqlite3.connect(DB_NAME)


def init_db():
    """Create the coins table if it does not already exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS coins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT UNIQUE NOT NULL,
            alert_price REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def insert_coin(symbol, alert_price):
    """Insert a new coin row. Returns True if added, False if already exists."""
    clean_symbol = symbol.strip().upper()
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO coins (symbol, alert_price) VALUES (?, ?)",
            (clean_symbol, float(alert_price)),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # Triggered when symbol violates the UNIQUE constraint
        return False
    finally:
        conn.close()


def fetch_all_coins():
    """Return all saved coins as a list of (symbol, alert_price) tuples."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT symbol, alert_price FROM coins ORDER BY id ASC")
    rows = cursor.fetchall()

    conn.close()
    return rows


def update_alert_price(symbol, new_alert_price):
    """Update alert_price for a symbol. Returns True if a row was updated."""
    clean_symbol = symbol.strip().upper()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coins SET alert_price = ? WHERE symbol = ?",
        (float(new_alert_price), clean_symbol),
    )
    conn.commit()
    updated = cursor.rowcount > 0

    conn.close()
    return updated


def delete_coin(symbol):
    """Delete a coin row by symbol. Returns True if a row was removed."""
    clean_symbol = symbol.strip().upper()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM coins WHERE symbol = ?", (clean_symbol,))
    conn.commit()
    deleted = cursor.rowcount > 0

    conn.close()
    return deleted