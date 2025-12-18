from flask import Flask
from .mongo import mongo
from .auth import auth as auth_blueprint
from .feedback import feedback_bp as feedback_blueprint
from .main import main as main_blueprint
from .notifications import notifications_bp as notifications_blueprint  # Correct import for notifications

def create_app():
    app = Flask(__name__, static_folder='static')
    app.config.from_object('config.config.Config')

    mongo.init_app(app)

    app.register_blueprint(auth_blueprint)
    app.register_blueprint(feedback_blueprint)
    app.register_blueprint(main_blueprint)
    app.register_blueprint(notifications_blueprint)  # Register notifications blueprint

    return app
