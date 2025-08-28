
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Message, Project, User, Proposal
from .. import db

bp = Blueprint("messages", __name__, template_folder="../templates/messages")

@bp.route("/inbox")
@login_required
def inbox():
    # Show the latest 30 messages involving the user
    msgs = Message.query.filter((Message.sender_id==current_user.id) | (Message.recipient_id==current_user.id))\
            .order_by(Message.created_at.desc()).limit(30).all()
    return render_template("messages/inbox.html", messages=msgs)

@bp.route("/thread/<int:project_id>/<int:other_id>")
@login_required
def thread(project_id, other_id):
    project = Project.query.get_or_404(project_id)
    other = User.query.get_or_404(other_id)
    msgs = Message.query.filter_by(project_id=project.id).filter(
        ((Message.sender_id==current_user.id) & (Message.recipient_id==other.id)) |
        ((Message.sender_id==other.id) & (Message.recipient_id==current_user.id))
    ).order_by(Message.created_at.asc()).all()
    return render_template("messages/thread.html", project=project, other=other, messages=msgs)

@bp.route("/send", methods=["POST"])
@login_required
def send():
    project_id = int(request.form.get("project_id"))
    recipient_id = int(request.form.get("recipient_id"))
    body = request.form.get("body")
    msg = Message(project_id=project_id, sender_id=current_user.id, recipient_id=recipient_id, body=body)
    db.session.add(msg); db.session.commit()
    flash("Mensagem enviada.", "success")
    return redirect(url_for("messages.thread", project_id=project_id, other_id=recipient_id))
