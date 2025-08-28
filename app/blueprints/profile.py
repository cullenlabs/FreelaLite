
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Profile, User
from .. import db

bp = Blueprint("profile", __name__, template_folder="../templates/profile")

@bp.route("/<int:user_id>")
def view(user_id):
    user = User.query.get_or_404(user_id)
    return render_template("profile/view.html", user=user)

@bp.route("/edit", methods=["GET", "POST"])
@login_required
def edit():
    profile = current_user.profile
    if request.method == "POST":
        profile.title = request.form.get("title")
        profile.bio = request.form.get("bio")
        profile.hourly_rate = request.form.get("hourly_rate") or None
        profile.location = request.form.get("location")
        profile.website = request.form.get("website")
        profile.github = request.form.get("github")
        profile.linkedin = request.form.get("linkedin")
        db.session.commit()
        flash("Perfil atualizado.", "success")
        return redirect(url_for("profile.view", user_id=current_user.id))
    return render_template("profile/edit.html", profile=profile)
