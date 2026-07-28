from flask import Blueprint, request
from marshmallow import ValidationError

from app.extensions import db
from app.models.exercise import Exercise
from app.models.workout import Workout
from app.models.workout_exercise import WorkoutExercise
from app.schemas.workout_exercise_schema import workout_exercise_schema

workout_exercises_bp = Blueprint("workout_exercises", __name__)


@workout_exercises_bp.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise(workout_id, exercise_id):
    # 1. Check if foreign key entities exist
    workout = db.session.get(Workout, workout_id)
    if not workout:
        return {"error": "Workout not found"}, 404

    exercise = db.session.get(Exercise, exercise_id)
    if not exercise:
        return {"error": "Exercise not found"}, 404

    # 2. Get payload and inject route params
    data = request.get_json() or {}
    data["workout_id"] = workout_id
    data["exercise_id"] = exercise_id

    # 3. Validate payload with Marshmallow schema
    try:
        workout_exercise = workout_exercise_schema.load(data)
    except ValidationError as err:
        return {"errors": err.messages}, 400

    # 4. Save to database
    db.session.add(workout_exercise)
    db.session.commit()

    return workout_exercise_schema.dump(workout_exercise), 201