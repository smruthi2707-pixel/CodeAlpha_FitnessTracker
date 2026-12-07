MET_VALUES = {
    'walking': 3.5,
    'running': 8.0,
    'cycling': 6.0,
    'swimming': 6.0,
    'yoga': 2.5,
    'strength': 5.0,
    'cardio': 7.0,
    'other': 3.0,
}


def calculate_calories(workout_type, duration, weight):

    if weight is None or weight <= 0 or duration <= 0:
        return None

    met = MET_VALUES.get(workout_type, 3.0)

    calories = (met * 3.5 * float(weight) * duration) / 200

    return round(calories, 2)