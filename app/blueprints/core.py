
from flask import Blueprint, render_template, request
from ..models import Project, User
from .. import db

bp = Blueprint("core", __name__)

@bp.route("/")
def index():
    q = request.args.get("q", "").strip()
    projects = Project.query.order_by(Project.created_at.desc())
    if q:
        projects = projects.filter(Project.title.ilike(f"%{q}%"))
    projects = projects.limit(20).all()
    freelancers = User.query.filter_by(role="freelancer").limit(12).all()
    return render_template("index.html", projects=projects, freelancers=freelancers, q=q)
