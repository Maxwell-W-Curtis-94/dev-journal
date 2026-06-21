# entry point
from journal.cli import app
from journal.database import init_db

# init database
init_db()
# start cli
app()
