def create_app():
    from flask import Flask
    from .routes import bp
    app = Flask(__name__)
    app.config["JSON_SORT_KEYS"] = False
    app.register_blueprint(bp)
    return app
