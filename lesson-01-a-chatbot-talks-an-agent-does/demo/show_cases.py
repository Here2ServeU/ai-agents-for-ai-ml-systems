"""Print the five cases for the lab."""
import json

for number, case in json.load(open("data/cases.json", encoding="utf-8")).items():
    print(f"{number}. Task: {case['task']}\n   So far: {case['so_far']}")
    for letter, choice in case["choices"].items():
        print(f"     {letter}) {choice}")
