
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import User, Profile
from .. import db

bp = Blueprint("auth", __name__, template_folder="../templates/auth")

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash("Bem-vindo!", "success")
            return redirect(url_for("core.index"))
        flash("Credenciais inválidas.", "error")
    return render_template("auth/login.html")

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        role = request.form.get("role")
        if User.query.filter_by(email=email).first():
            flash("Email já registrado.", "error")
            return redirect(url_for("auth.register"))
        user = User(name=name, email=email, role=role, password_hash=generate_password_hash(password))
        db.session.add(user); db.session.commit()
        prof = Profile(user_id=user.id, title="", bio="")
        db.session.add(prof); db.session.commit()
        login_user(user)
        flash("Conta criada!", "success")
        return redirect(url_for("profile.view", user_id=user.id))
    return render_template("auth/register.html")

@bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sessão encerrada.", "info")
    return redirect(url_for("core.index"))
