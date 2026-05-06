import sqlite3

DB = "leads.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS leads (
        phone TEXT PRIMARY KEY,
        name TEXT,
        email TEXT,
        goal TEXT,
        experience TEXT,
        timeline TEXT,
        status TEXT,
        followup_sent INTEGER
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_lead(user_id, phone, **k):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    INSERT OR REPLACE INTO leads VALUES (?,?,?,?,?,?,?,?)
    """, (
        phone,
        k.get("name"),
        k.get("email"),
        k.get("goal"),
        k.get("experience"),
        k.get("timeline"),
        "new",
        0
    ))

    conn.commit()
    conn.close()


def get_lead(user_id, phone):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("SELECT * FROM leads WHERE phone=?", (phone,))
    row = c.fetchone()

    conn.close()

    if not row:
        return {}

    return {
        "name": row[1],
        "email": row[2],
        "goal": row[3],
        "experience": row[4],
        "timeline": row[5],
        "status": row[6],
        "followup_sent": row[7]
    }


def get_all_leads():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("SELECT * FROM leads")
    rows = c.fetchall()

    conn.close()

    return [
        {
            "phone": r[0],
            "name": r[1],
            "email": r[2],
            "goal": r[3],
            "status": r[6],
            "followup_sent": r[7]
        }
        for r in rows
    ]


def mark_followup_sent(phone):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute(
        "UPDATE leads SET followup_sent=1 WHERE phone=?",
        (phone,)
    )

    conn.commit()
    conn.close()


def append_history(phone, message):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    INSERT INTO history (phone, message)
    VALUES (?, ?)
    """, (phone, message))

    conn.commit()
    conn.close()


def get_history(phone):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    SELECT message FROM history
    WHERE phone=?
    """, (phone,))

    rows = c.fetchall()

    conn.close()

    return [r[0] for r in rows]