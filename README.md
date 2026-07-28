# Workout API

## Description

A Flask REST API for tracking workouts and exercises.

The API allows trainers to:
- Create workouts
- Create exercises
- Add exercises to workouts
- View workout information
- Delete workouts and exercises


## Installation

Clone repository:

git clone <your-repo-url>

Enter project:

cd workout-api


Install dependencies:

pipenv install


Activate environment:

pipenv shell


Run migrations:

flask db upgrade


Seed database:

python seed.py


## Running Application

flask run


Server:

http://127.0.0.1:5000


## Endpoints


### Workouts

GET /workouts

Returns all workouts.


GET /workouts/<id>

Returns one workout.


POST /workouts

Creates workout.


DELETE /workouts/<id>

Deletes workout.



### Exercises


GET /exercises

Returns exercises.


GET /exercises/<id>

Returns one exercise.


POST /exercises

Creates exercise.


DELETE /exercises/<id>

Deletes exercise.



### Workout Exercises


POST

/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises

Adds exercise to workout with reps, sets and duration.