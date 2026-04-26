from app import db
import sqlalchemy as sa
import sqlalchemy.orm as so
from typing import Optional
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import login

@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))

class User(UserMixin,db.Model):
    id: so.Mapped[int]=so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True, unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))
    stats: so.WriteOnlyMapped["Stat"]=so.relationship(back_populates="user")

    def __repr__(self):
        return '<User {}>'.format(self.username)
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
class Stat(db.Model):
    id: so.Mapped[int]=so.mapped_column(primary_key=True)
    carb: so.Mapped[int]=so.mapped_column(sa.Integer)
    fat: so.Mapped[int]=so.mapped_column(sa.Integer)
    protien: so.Mapped[int]=so.mapped_column(sa.Integer)
    healthy: so.Mapped[str]=so.mapped_column(sa.String(20))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("user.id"))
    date: so.Mapped[datetime]=so.mapped_column(sa.DateTime,default=datetime.utcnow)
    user: so.Mapped[User]=so.relationship(back_populates="stats")