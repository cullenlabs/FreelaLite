
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Project, Proposal
from .. import db

bp = Blueprint("proposals", __name__, template_folder="../templates/proposals")

@bp.route("/create/<int:project_id>", methods=["POST"])
@login_required
def create(project_id):
    project = Project.query.get_or_404(project_id)
    amount = int(request.form.get("amount"))
    days = int(request.form.get("days"))
    cover = request.form.get("cover_letter")
    if current_user.role != "freelancer":
        flash("Apenas freelancers podem enviar propostas.", "error")
        return redirect(url_for("projects.detail", project_id=project.id))
    exists = Proposal.query.filter_by(project_id=project.id, freelancer_id=current_user.id).first()
    if exists:
        flash("Você já enviou uma proposta para este projeto.", "info")
        return redirect(url_for("projects.detail", project_id=project.id))
    prop = Proposal(project_id=project.id, freelancer_id=current_user.id, amount=amount, days=days, cover_letter=cover)
    db.session.add(prop); db.session.commit()
    flash("Proposta enviada!", "success")
    return redirect(url_for("projects.detail", project_id=project.id))

@bp.route("/<int:proposal_id>/set_status", methods=["POST"])
@login_required
def set_status(proposal_id):
    prop = Proposal.query.get_or_404(proposal_id)
    if prop.project.client_id != current_user.id:
        flash("Sem permissão.", "error")
        return redirect(url_for("projects.detail", project_id=prop.project_id))
    status = request.form.get("status")
    if status in {"pending", "accepted", "rejected"}:
        prop.status = status
        db.session.commit()
        flash("Status atualizado.", "success")
    return redirect(url_for("projects.detail", project_id=prop.project_id))
