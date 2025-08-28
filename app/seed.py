
from werkzeug.security import generate_password_hash
from . import db
from .models import User, Profile, Project, Proposal, Message, Review

def seed_demo_data():
    # Users
    client = User(email="client@example.com", name="Acme Client", password_hash=generate_password_hash("password"), role="client")
    dev = User(email="dev@example.com", name="Jane Dev", password_hash=generate_password_hash("password"), role="freelancer")
    db.session.add_all([client, dev])
    db.session.commit()

    # Profiles
    db.session.add_all([
        Profile(user_id=client.id, title="Product Owner", bio="We build cool stuff.", location="Remote"),
        Profile(user_id=dev.id, title="Full-Stack Developer", bio="Python/Flask + React.", hourly_rate=50, location="Lisbon", github="https://github.com/example")
    ])
    db.session.commit()

    # Project
    proj = Project(client_id=client.id, title="Landing page in Flask", description="Need a landing page with contact form.", budget=500)
    db.session.add(proj); db.session.commit()

    # Proposal
    prop = Proposal(project_id=proj.id, freelancer_id=dev.id, amount=450, days=5, cover_letter="I'd love to help. See my portfolio.")
    db.session.add(prop); db.session.commit()

    # Message
    db.session.add(Message(project_id=proj.id, sender_id=client.id, recipient_id=dev.id, body="Thanks for your proposal!"))
    db.session.commit()

    # Review (example of client reviewing freelancer)
    db.session.add(Review(project_id=proj.id, author_id=client.id, target_id=dev.id, rating=5, text="Great work!"))
    db.session.commit()
