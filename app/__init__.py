from flask import Flask
from .extensions import db, migrate, login_manager
from .models import User
from .config import Config
from .configutils import ensure_upload_folder
from .main.routes import main_bp
from .post.routes import post_bp
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Ensure upload folder exists
    ensure_upload_folder(app.config.get("UPLOAD_FOLDER", "uploads"))

    # Import blueprints
    from .auth.routes import auth
    from .profile.routes import profile_bp
    from .main.routes import main_bp
    from .post.routes import post_bp
    from .train.routes import train_bp
    # Register blueprints
    app.register_blueprint(auth)
    app.register_blueprint(profile_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(train_bp)
    app.register_blueprint(post_bp, url_prefix='/post')

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    return app