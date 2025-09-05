import cv2
import numpy as np


def create_test_images():
    print("🖼️ Test şəkilləri yaradılır...")

    # Kitap şəkli
    kitap = np.ones((500, 400, 3), dtype=np.uint8) * 255
    cv2.rectangle(kitap, (100, 100), (300, 300), (255, 220, 200), -1)
    cv2.circle(kitap, (170, 200), 25, (0, 0, 0), -1)
    cv2.circle(kitap, (230, 200), 25, (0, 0, 0), -1)
    cv2.ellipse(kitap, (200, 270), (80, 30), 0, 0, 180, (0, 0, 255), 3)
    cv2.imwrite("test_kitap.jpg", kitap)

    # Uşaq şəkli
    cocuk = np.ones((400, 400, 3), dtype=np.uint8) * 255
    cv2.rectangle(cocuk, (50, 50), (350, 350), (255, 230, 210), -1)
    cv2.circle(cocuk, (150, 180), 20, (0, 0, 0), -1)
    cv2.circle(cocuk, (250, 180), 20, (0, 0, 0), -1)
    cv2.ellipse(cocuk, (200, 280), (70, 25), 0, 0, 180, (255, 0, 0), 2)
    cv2.imwrite("test_cocuk.jpg", cocuk)

    print("✅ test_kitap.jpg və test_cocuk.jpg yaradıldı")


if __name__ == "__main__":
    create_test_images()