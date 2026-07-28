from marshmallow import fields, validate

from app.extensions import ma
from app.models.workout_exercise import WorkoutExercise


class WorkoutExerciseSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = WorkoutExercise
        load_instance = True
        include_fk = True

    reps = fields.Integer(
        validate=validate.Range(min=0)
    )

    sets = fields.Integer(
        validate=validate.Range(min=0)
    )

    duration_seconds = fields.Integer(
        validate=validate.Range(min=0)
    )


workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)