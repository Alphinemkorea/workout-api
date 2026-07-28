from marshmallow import fields, validate

from app.extensions import ma
from app.models.workout import Workout


class WorkoutSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Workout
        load_instance = True

    date = fields.Date(required=True)

    duration_minutes = fields.Integer(
        required=True,
        validate=validate.Range(
            min=1,
            error="Duration must be at least 1 minute."
        )
    )

    notes = fields.String(
        required=False,
        validate=validate.Length(
            min=3,
            error="Notes must be at least 3 characters."
        )
    )


workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)