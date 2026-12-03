
from pathlib import Path

from flask import Flask

from .database import initialize_database
from .routes import api


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_mapping(
        DATABASE=str(
            Path(app.instance_path)
            / "transactions.sqlite3"
        )
    )

    if test_config is not None:
        app.config.update(test_config)

    initialize_database(app.config["DATABASE"])

    app.register_blueprint(api)

    return app
