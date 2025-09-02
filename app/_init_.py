# import os
# from flask import Flask
# from .extensions import db, migrate, login_manager
# from .configutils import ensure_upload_folder
# from .models import User
# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from flask_login import LoginManager
# from flask_migrate import Migrate
# from .models import db
# db = SQLAlchemy()
# migrate = Migrate()
# login_manager = LoginManager()

# migrate = Migrate(app, db)
# def create_app():
#     app = Flask(__name__)
#     app.config['SECRET_KEY'] = 'f106cd7e5a42650a76bb102f06b060711e85a34c683923c25e7ff6fa81aa0fcf'
#     app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'



#     # Initialize extensions
#     db.init_app(app)
#     migrate.init_app(app, db)
#     login_manager.init_app(app)
#     login_manager.login_view = 'login'

    


#     # Ensure upload folder exists
#     ensure_upload_folder(app.config.get("UPLOAD_FOLDER"))


#     # Blueprints
#     from .auth.routes import auth_bp
#     from .profile.routes import profile_bp


#     app.register_blueprint(auth_bp)
#     app.register_blueprint(profile_bp)


#     @login_manager.user_loader
#     def load_user(user_id):
#         return User.query.get(int(user_id))


#     @app.route("/")
#     def index():
#         from flask_login import current_user
#         from flask import redirect, url_for
#         if current_user.is_authenticated:
#             return redirect(url_for("profile.edit_profile"))
#         return redirect(url_for("auth.login"))
#     return app

from flask import Flask
from .extensions import db, migrate, login_manager
from .models import User
from .config import Config
from .configutils import ensure_upload_folder

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Ensure upload folder exists
    ensure_upload_folder(app.config["UPLOAD_FOLDER"])

    # Blueprints
    from .auth.routes import auth_bp
    from .profile.routes import profile_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(profile_bp)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    return app
