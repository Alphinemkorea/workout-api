from flask import Blueprint, request
from marshmallow import ValidationError

from app.extensions import db
from app.models.workout import Workout
from app.schemas.workout_schema import (
    workout_schema,
    workouts_schema
)

workouts_bp = Blueprint("workouts", __name__)


# GET all workouts
@workouts_bp.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return workouts_schema.dump(workouts), 200


# GET one workout
@workouts_bp.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return {"error": "Workout not found"}, 404

    return workout_schema.dump(workout), 200


# POST workout
@workouts_bp.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json()

    if not data:
        return {"error": "No input data provided"}, 400

    try:
        workout = workout_schema.load(data)
    except ValidationError as err:
        return {"errors": err.messages}, 400

    db.session.add(workout)
    db.session.commit()

    return workout_schema.dump(workout), 201


# DELETE workout
@workouts_bp.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return {"error": "Workout not found"}, 404

    db.session.delete(workout)
    db.session.commit()

    return {"message": "Workout deleted"}, 200