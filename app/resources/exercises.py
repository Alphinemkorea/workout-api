from flask import Blueprint, request
from marshmallow import ValidationError

from app.extensions import db
from app.models.exercise import Exercise
from app.schemas.exercise_schema import (
    exercise_schema,
    exercises_schema
)

exercises_bp = Blueprint("exercises", __name__)


# GET all exercises
@exercises_bp.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    return exercises_schema.dump(exercises), 200


# GET one exercise
@exercises_bp.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    return exercise_schema.dump(exercise), 200


# POST exercise
@exercises_bp.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json()

    if not data:
        return {"error": "No input data provided"}, 400

    try:
        exercise = exercise_schema.load(data)
    except ValidationError as err:
        return {"errors": err.messages}, 400

    db.session.add(exercise)
    db.session.commit()

    return exercise_schema.dump(exercise), 201


# DELETE exercise
@exercises_bp.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    db.session.delete(exercise)
    db.session.commit()

    return {"message": "Exercise deleted"}, 200