import os
from app import helpers
from app.models import User, make_user as mk
import app.db as database


def run():
    # helpers.unused() in a comment must not count
    u = mk("ana")
    helpers.greet(u)
    database.connect()
    return os.getcwd()
