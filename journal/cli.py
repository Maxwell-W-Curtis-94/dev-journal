import typer

from journal.database import add_entry, update_entry, delete_entry, get_entry
from journal.models import JournalEntry

app = typer.Typer()


@app.command("add")
def add_text(entry_text: str):
    response_message = add_entry(JournalEntry(entry_text=entry_text))
    print(response_message)


@app.command("update")
def update_text(entry_id: int, entry_text: str):
    response_message = update_entry(JournalEntry(entry_id=entry_id, entry_text=entry_text))
    print(response_message)


@app.command("delete")
def delete_text(entry_id: int):
    response_message = delete_entry(entry_id=entry_id)
    print(response_message)


@app.command("get")
def get_text(entry_id: int):
    response_message = get_entry(entry_id)
    print(response_message)
