# -*- coding: utf-8 -*-
import json

def load_data():
    with open("data.json", "r", encoding="utf-8") as f:
        return json.load(f)

scores = {"природа": 0, "техніка": 0, "людина": 0, "творчість": 0, "знакова": 0}

obj = load_data()

for el in obj:
    answer = obj[el]['answers'][0]
    if answer == "Спостерігати за природою, рослинами чи тваринами.":
        scores["природа"] += 1
    elif answer == "Розбиратися, як працюють різні механізми.":
        scores["техніка"] += 1
    elif answer == "Взаємодіяти з людьми та допомагати їм.":
        scores["людина"] += 1
    elif answer == "Займатись творчістю, створювати щось нове.":
        scores["творчість"] += 1
    elif answer == "Працювати з числами, інформацією або документами.":
        scores["знакова"] += 1

print(json.dumps(scores, ensure_ascii=False, indent=4))

answers = answer = obj[el]['answers']
