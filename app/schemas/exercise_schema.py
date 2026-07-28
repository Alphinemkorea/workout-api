from marshmallow import fields, validate

from app.extensions import ma
from app.models.exercise import Exercise


class ExerciseSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Exercise
        load_instance = True

    name = fields.String(
        required=True,
        validate=validate.Length(
            min=2,
            error="Exercise name must be at least 2 characters."
        )
    )

    category = fields.String(
        required=True,
        validate=validate.Length(
            min=2,
            error="Category must be at least 2 characters."
        )
    )

    equipment_needed = fields.Boolean(required=True)


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)