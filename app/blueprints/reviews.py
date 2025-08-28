
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Review, Project, User
from .. import db

bp = Blueprint("reviews", __name__, template_folder="../templates/reviews")

@bp.route("/create/<int:project_id>/<int:target_id>", methods=["GET", "POST"])
@login_required
def create(project_id, target_id):
    project = Project.query.get_or_404(project_id)
    target = User.query.get_or_404(target_id)
    if request.method == "POST":
        rating = int(request.form.get("rating"))
        text = request.form.get("text")
        rev = Review(project_id=project.id, author_id=current_user.id, target_id=target.id, rating=rating, text=text)
        db.session.add(rev); db.session.commit()
        flash("Avaliação publicada.", "success")
        return redirect(url_for("profile.view", user_id=target.id))
    return render_template("reviews/create.html", project=project, target=target)
