from pathlib import Path

import pytest
from journal import database
from _pytest.monkeypatch import MonkeyPatch

from journal.models import JournalEntry


@pytest.fixture
def init_database():
    monkey_patcher = MonkeyPatch()
    monkey_patcher.setattr(database, "DB_PATH", "test/test_entries.db")
    database.init_db()


def test_valid_add_entry():
    test_model = JournalEntry(entry_text="testing add entry")
    response_message = database.add_entry(test_model)
    assert response_message == "Success! 1 row added."

def test_bad_add_entry():
    # i would like 
    # test_model = JournalEntry(entry_text="testing add entry")
    # response_message = database.add_entry(test_model)
    # assert response_message == "Success! 1 row added."
    pass
