from PIL import Image

def preprocess_image(image_path):
    img = Image.open(image_path).convert("RGB")
    return img
