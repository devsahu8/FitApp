from app import app,db
from flask import render_template,redirect,url_for,flash,session
from flask_login import current_user,login_user,logout_user,login_required
from app.forms import IndexForm,LoginForm,RegistrationForm
from app.modal import User,Stat
import sqlalchemy as sa
from datetime import date
from sqlalchemy import func

@app.route("/stats")
@login_required
def stats():
    stats=db.session.scalars(sa.select(Stat).where(Stat.user_id==current_user.id)).all()
    return render_template("stats.html",stats=stats)

@app.route("/",methods=["GET","POST"])
@app.route("/index",methods=["GET","POST"])
@login_required
def index():
    form=IndexForm()
    if form.validate_on_submit():
        session["egg"]=form.egg.data
        session["roti"]=form.roti.data
        session["chicken"]=form.chicken.data
        session["rice"]=form.rice.data
        session["extra"]=form.extra.data
        session["oily"]=form.oily.data
        
        return redirect(url_for("calculate"))
    return render_template("index.html",form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(
            sa.select(User).where(User.username == form.username.data))
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        return redirect(url_for('index'))
    return render_template('login.html', title='Sign In', form=form)

@app.route("/calculate")
@login_required
def calculate():
    egg = int(session.get("egg", 0))
    roti = int(session.get("roti", 0))
    chicken = int(session.get("chicken", 0))
    rice = int(session.get("rice", 0))
    extra = session.get("extra")
    oily = session.get("oily")

    
    protein = (egg * 6) + (roti * 2) + (chicken * 0.25)

    
    carbs = (roti * 15) + (rice * 20)

    
    fat = (egg * 5)

    if extra == "yes":
        fat += 5
        carbs += 5

    if oily == "yes":
        fat += 10

    
    calories = (protein * 4) + (carbs * 4) + (fat * 9)

    
    if protein >= 100:
        healthy = "Yes"
    else:
        healthy = "No"

    today=date.today()
    last_stat_date=db.session.scalar(sa.select(Stat).where(sa.func.date(Stat.date)==today,Stat.user_id==current_user.id))
    if last_stat_date is not None:
        flash("This Stat will not be saved to database as you have already saved one today.")
    else:
        stat=Stat(protien=protein,fat=fat,carb=carbs,healthy=healthy,user_id=current_user.id)
        db.session.add(stat)
        db.session.commit()
        flash("This stat has been saved in database for today.")
    return render_template("calculate.html",protein=protein,fat=fat,healthy=healthy,calories=calories,carbs=carbs,extra=extra,oily=oily)
    
