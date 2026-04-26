from app import app

import sqlalchemy as sa
import sqlalchemy.orm as so
from app import app, db
from app.modal import User, Stat

@app.shell_context_processor
def make_shell_context():
    return {'sa': sa, 'so': so, 'db': db, 'User': User, 'Stat': Stat}