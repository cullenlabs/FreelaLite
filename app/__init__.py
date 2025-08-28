
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from .config import Config

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Blueprints
    from .blueprints.auth import bp as auth_bp
    from .blueprints.projects import bp as projects_bp
    from .blueprints.proposals import bp as proposals_bp
    from .blueprints.messages import bp as messages_bp
    from .blueprints.reviews import bp as reviews_bp
    from .blueprints.profile import bp as profile_bp
    from .blueprints.core import bp as core_bp

    app.register_blueprint(core_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(profile_bp, url_prefix="/profile")
    app.register_blueprint(projects_bp, url_prefix="/projects")
    app.register_blueprint(proposals_bp, url_prefix="/proposals")
    app.register_blueprint(messages_bp, url_prefix="/messages")
    app.register_blueprint(reviews_bp, url_prefix="/reviews")

    # CLI helpers
    @app.cli.command("db_create")
    def db_create():
        with app.app_context():
            db.create_all()
            print("Database tables created.")

    @app.cli.command("seed_demo")
    def seed_demo():
        from .seed import seed_demo_data
        with app.app_context():
            seed_demo_data()
            print("Seeded demo data.")

    return app
