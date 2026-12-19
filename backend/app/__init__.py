# from flask import Flask
# def create_app():
#     app=Flask(__name__)
#     return app

# from flask import Flask
# from app.config import Config
# from app.extenstion import db

# def create_app():
#     app=Flask(__name__)
#     app.config.from_object(Config)
#     db.init_app(app)
    
#     from app.models import Calculation
#     return app

from flask import Flask
from app.config import Config
from app.extenstion import db

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)
    db.init_app(app)

    from app.models import Calculation
    from app.rotues.routes import calc_bp

    app.register_blueprint(calc_bp)

    return app