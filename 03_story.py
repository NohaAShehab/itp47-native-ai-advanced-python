import json

settings = json.loads('{"threshold": "0.8"}')   # read from a file

def is_confident(score: float, threshold: float) -> bool:
    return score >= threshold

print(is_confident(0.93, settings["threshold"]))
