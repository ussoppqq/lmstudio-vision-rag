import cv2
import os

def save_result(results, output_path):
    annotated = results[0].plot()
    cv2.imwrite(output_path, annotated)
