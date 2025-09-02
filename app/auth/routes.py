from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.extensions import db
from app.forms import RegistrationForm, LoginForm
from app.models import User, UserProfile

# Define blueprint
# auth = Blueprint("auth", __name__, url_prefix="")  # Use this name consistently
auth = Blueprint("auth", __name__, url_prefix="/auth")

@auth.route("/signup/", methods=["GET", "POST"])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for("profile.edit_profile"))

    form = RegistrationForm()
    if form.validate_on_submit():
        # Check uniqueness
        if User.query.filter_by(username=form.username.data.strip()).first():
            flash("Username is already taken.", "danger")
            return render_template("auth/signup.html", form=form, title="Signup")

        if User.query.filter_by(email=form.email.data.strip().lower()).first():
            flash("Email is already registered.", "danger")
            return render_template("auth/signup.html", form=form, title="Signup")

        # Create user
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.strip().lower()
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()

        # Create user profile
        profile = UserProfile(user_id=user.id)
        db.session.add(profile)
        db.session.commit()

        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/signup.html", form=form, title="Signup")


@auth.route("/login/", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("profile.edit_profile"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data.strip()).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Logged in successfully.", "success")
            return redirect(url_for("profile.edit_profile"))
        flash("Invalid username or password.", "danger")

    return render_template("auth/login.html", form=form, title="Login")


@auth.route("/logout/")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
