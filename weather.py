import random


def get_temperature():
    return random.randint(-10, 40)


def describe_weather():
    temperature = get_temperature()
    if temperature < 0:
        return "Freezing"
    if temperature < 15:
        return "Cold"
    if temperature < 25:
        return "Pleasant"
    return "Hot"


# Backward-compatible spelling used in the original exercise.
describe_wether = describe_weather
