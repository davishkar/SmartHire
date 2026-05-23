from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    from app.auth     import auth     as auth_bp
    from app.main     import main     as main_bp
    from app.employer import employer as employer_bp
    from app.seeker   import seeker   as seeker_bp
    from app.admin    import admin    as admin_bp
    from app.reports  import reports  as reports_bp
    from app.profile  import profile  as profile_bp
    from app.company  import company  as company_bp
    from app.chat     import chat     as chat_bp

    app.register_blueprint(auth_bp,     url_prefix='/auth')
    app.register_blueprint(main_bp)
    app.register_blueprint(employer_bp, url_prefix='/employer')
    app.register_blueprint(seeker_bp,   url_prefix='/seeker')
    app.register_blueprint(admin_bp,    url_prefix='/admin')
    app.register_blueprint(reports_bp,  url_prefix='/reports')
    app.register_blueprint(profile_bp,  url_prefix='/profile')
    app.register_blueprint(company_bp,  url_prefix='/company')
    app.register_blueprint(chat_bp,     url_prefix='/chat')

    # ── Custom error pages (BUG-004 fix) ──────────────────────────────────
    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template('errors/404.html'), 500

    return app
