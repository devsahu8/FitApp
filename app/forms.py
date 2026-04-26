from flask_wtf import FlaskForm
from wtforms import IntegerField, RadioField, SubmitField, SelectField,StringField,PasswordField,BooleanField
from wtforms.validators import DataRequired, NumberRange,ValidationError
from app.modal import User
from app import db
import sqlalchemy as sa


class IndexForm(FlaskForm):
    egg = IntegerField("How many eggs you had today?",validators=[DataRequired(), NumberRange(min=-1)])
    roti = IntegerField("How many Roti?",validators=[DataRequired(), NumberRange(min=-1)])
    rice = SelectField("Rice amount",choices=[("0", "None"),("1", "Little"),("2", "Medium"),("3", "A lot")],default="None")
    chicken = IntegerField("How much chicken (grams)",validators=[DataRequired(), NumberRange(min=-1)])
    extra = RadioField("Anything Extra? (adds 5g fat + 5g carbs)",choices=[("yes", "Yes"), ("no", "No")],default="no")
    oily = RadioField("Anything Oily?",choices=[("yes", "Yes"), ("no", "No")],default="no")
    submit = SubmitField("submit")

class LoginForm(FlaskForm):
    username=StringField("Enter username",validators=[DataRequired()])
    password=PasswordField("Enter Password",validators=[DataRequired()])
    remember_me=BooleanField("Remember me")
    submit=SubmitField("submit")




class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Register')

    def validate_username(self, username):
        user = db.session.scalar(sa.select(User).where(
            User.username == username.data))
        if user is not None:
            raise ValidationError('Please use a different username.')