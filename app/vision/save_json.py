import json
import os

def save_detection_json(objects, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w") as f:
        json.dump(objects, f, indent=2)
