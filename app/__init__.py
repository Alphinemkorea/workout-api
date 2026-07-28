from flask import Flask

from app.config import Config
from app.extensions import db, migrate, ma


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)

    from app.resources.workouts import workouts_bp
    from app.resources.exercises import exercises_bp
    from app.resources.workout_exercises import workout_exercises_bp

    app.register_blueprint(workouts_bp)
    app.register_blueprint(exercises_bp)
    app.register_blueprint(workout_exercises_bp)

    return app