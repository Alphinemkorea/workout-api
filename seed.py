from datetime import date

from app import create_app
from app.extensions import db
from app.models.workout import Workout
from app.models.exercise import Exercise
from app.models.workout_exercise import WorkoutExercise

app = create_app()

with app.app_context():

    # Clear database
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Exercises
    squat = Exercise(
        name="Squat",
        category="Legs",
        equipment_needed=False
    )

    bench = Exercise(
        name="Bench Press",
        category="Chest",
        equipment_needed=True
    )

    db.session.add_all([squat, bench])
    db.session.commit()

    # Workout
    workout = Workout(
        date=date.today(),
        duration_minutes=60,
        notes="Upper body session"
    )

    db.session.add(workout)
    db.session.commit()

    # Join table
    we = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=bench.id,
        reps=10,
        sets=4,
        duration_seconds=0
    )

    db.session.add(we)
    db.session.commit()

    print("Database seeded successfully!")