"""Two working tools for Lesson 2.1, and a count of how often each one was used."""
import json

calls = []


def _data():
    with open("data/shelter.json", encoding="utf-8") as file:
        return json.load(file)


def find_pet(name):
    calls.append(f"find_pet({name})")
    return _data()["pets"][name]["status"]


def open_hours(day):
    calls.append(f"open_hours({day})")
    return _data()["hours"][day]
