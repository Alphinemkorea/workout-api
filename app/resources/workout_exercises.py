from flask import Blueprint, request

from app.extensions import db

from app.models.workout_exercise import WorkoutExercise
from app.models.workout import Workout
from app.models.exercise import Exercise

from app.schemas.workout_exercise_schema import (
    workout_exercise_schema
)


workout_exercises_bp = Blueprint(
    "workout_exercises",
    __name__
)


@workout_exercises_bp.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout:
        return {
            "error": "Workout not found"
        }, 404

    if not exercise:
        return {
            "error": "Exercise not found"
        }, 404


    data = request.get_json()


    workout_exercise = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data.get("reps"),
        sets=data.get("sets"),
        duration_seconds=data.get("duration_seconds")
    )


    db.session.add(workout_exercise)
    db.session.commit()


    return workout_exercise_schema.dump(
        workout_exercise
    ), 201