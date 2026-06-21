import sqlite3
from pathlib import Path

from journal.models import JournalEntry

DB_PATH = Path("journal_entries") / "dev_entries.db"


def init_db() -> None:
    # check if folder is there
    DB_PATH.parent.mkdir(exist_ok=True)
    # creating db connection
    with sqlite3.connect(database=DB_PATH) as conn:
        c = conn.cursor()
        # create the table if it does not exist
        create_table = "CREATE TABLE IF NOT EXISTS dev_entries (entry_id INTEGER PRIMARY KEY, entry_text TEXT NOT NULL , timestamp DATETIME NOT NULL)"
        c.execute(create_table)
        conn.commit()
        c.close()


def add_entry(entry: JournalEntry) -> str:
    # create connection
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        # insert the entry
        insert_query = "INSERT INTO dev_entries (entry_text, timestamp) VALUES (?,?)"
        c.execute(insert_query, (entry.entry_text, entry.timestamp))
        response_message = ""
        if c.rowcount > 0:
            response_message = f"Success! {c.rowcount} row added."
        else:
            response_message = "Failed to add new record."
        # commit and close
        conn.commit()
        c.close()
        return response_message


def get_entry(entry_id: int) -> JournalEntry | str:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        select_query = "SELECT entry_id, entry_text, timestamp FROM dev_entries WHERE entry_id = ?"
        c.execute(select_query, (entry_id,))
        row = c.fetchone()
        c.close()
        if row is None:
            return "No record found."
        else:
            return JournalEntry(entry_id=row[0], entry_text=row[1], timestamp=row[2])


def update_entry(entry: JournalEntry) -> str:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        update_query = "UPDATE dev_entries SET entry_text = ?, timestamp = ?  WHERE entry_id = ?"
        c.execute(update_query, (entry.entry_text, entry.timestamp, entry.entry_id))
        response_message = ""
        if c.rowcount > 0:
            response_message = f"Success! {c.rowcount} row updated."
        else:
            response_message = "No rows updated. (The ID might not exist or the value was already the same)"
        conn.commit()
        c.close()
        return response_message


def delete_entry(entry_id) -> str:
    # create connection
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        # insert the entry
        delete_query = "DELETE FROM dev_entries WHERE entry_id = ?"
        c.execute(delete_query, (entry_id,))
        response_message = ""
        if c.rowcount > 0:
            response_message = f"Success! {c.rowcount} row deleted."
        else:
            response_message = "No rows deleted. (The ID might not exist)"
        # commit and close
        conn.commit()
        c.close()
        return response_message
