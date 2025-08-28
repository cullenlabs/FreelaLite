
from datetime import datetime
from flask_login import UserMixin
from . import db

# Association table for skills-as-tags
user_skills = db.Table(
    "user_skills",
    db.Column("user_id", db.Integer, db.ForeignKey("user.id"), primary_key=True),
    db.Column("skill", db.String(64), primary_key=True),
)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(80), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="freelancer")  # 'client' or 'freelancer'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    profile = db.relationship("Profile", backref="user", uselist=False, cascade="all, delete-orphan")
    projects = db.relationship("Project", backref="client", lazy=True)
    proposals = db.relationship("Proposal", backref="freelancer", lazy=True)
    reviews_written = db.relationship("Review", foreign_keys="Review.author_id", backref="author", lazy=True)
    reviews_received = db.relationship("Review", foreign_keys="Review.target_id", backref="target", lazy=True)

class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String(120))
    bio = db.Column(db.Text)
    hourly_rate = db.Column(db.Integer)
    location = db.Column(db.String(120))
    website = db.Column(db.String(200))
    github = db.Column(db.String(200))
    linkedin = db.Column(db.String(200))

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String(140), nullable=False)
    description = db.Column(db.Text, nullable=False)
    budget = db.Column(db.Integer)  # simple budget field
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    proposals = db.relationship("Proposal", backref="project", lazy=True, cascade="all, delete-orphan")
    messages = db.relationship("Message", backref="project", lazy=True, cascade="all, delete-orphan")
    reviews = db.relationship("Review", backref="project", lazy=True, cascade="all, delete-orphan")

class Proposal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    freelancer_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    amount = db.Column(db.Integer, nullable=False)
    days = db.Column(db.Integer, nullable=False)
    cover_letter = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default="pending")  # pending, accepted, rejected

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    recipient_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    sender = db.relationship("User", foreign_keys=[sender_id])
    recipient = db.relationship("User", foreign_keys=[recipient_id])

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)  # who wrote
    target_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)  # who received
    rating = db.Column(db.Integer, nullable=False)  # 1..5
    text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
