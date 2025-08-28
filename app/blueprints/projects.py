
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Project, Proposal
from .. import db

bp = Blueprint("projects", __name__, template_folder="../templates/projects")

@bp.route("/")
def list():
    q = request.args.get("q", "").strip()
    qs = Project.query.order_by(Project.created_at.desc())
    if q:
        qs = qs.filter(Project.title.ilike(f"%{q}%"))
    projects = qs.all()
    return render_template("projects/list.html", projects=projects, q=q)

@bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if current_user.role != "client":
        flash("Apenas clientes podem publicar projetos.", "error")
        return redirect(url_for("projects.list"))
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        budget = request.form.get("budget") or None
        p = Project(client_id=current_user.id, title=title, description=description, budget=budget)
        db.session.add(p); db.session.commit()
        flash("Projeto publicado!", "success")
        return redirect(url_for("projects.detail", project_id=p.id))
    return render_template("projects/create.html")

@bp.route("/<int:project_id>")
def detail(project_id):
    project = Project.query.get_or_404(project_id)
    return render_template("projects/detail.html", project=project)
