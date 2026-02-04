from app.vision.preprocess import preprocess_image
from app.vision.detector import detect_objects, extract_objects
from app.vision.visualize import save_result
from app.vision.save_json import save_detection_json

IMAGE_PATH = "data/images/sample1.jpg"
IMAGE_OUT = "data/outputs/result1.jpg"
JSON_OUT = "data/outputs/result1.json"

image = preprocess_image(IMAGE_PATH)
results = detect_objects(image)

# visual output
save_result(results, IMAGE_OUT)

# structured output
objects = extract_objects(results)
save_detection_json(objects, JSON_OUT)

print("Vision detection completed")
print(f"- Image saved to {IMAGE_OUT}")
print(f"- JSON saved to {JSON_OUT}")
