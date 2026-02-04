import os
from app.vision.preprocess import preprocess_image
from app.vision.detector import detect_objects
from app.vision.visualize import save_result

IMAGE_PATH = "data/images/sample.jpg"
OUTPUT_PATH = "data/outputs/result.jpg"

image = preprocess_image(IMAGE_PATH)
results = detect_objects(image)
save_result(results, OUTPUT_PATH)

print("Object detection completed")
