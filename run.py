import os
import subprocess

print("🔧 Lazımlı kitabxanalar yoxlanılır...")

# Kitabxanaları yoxla
try:
    import cv2
    print(f"✅ OpenCV: {cv2.__version__}")
except ImportError:
    print("❌ OpenCV yüklü deyil, quraşdırılır...")
    os.system("pip install opencv-python")

try:
    import numpy as np
    print("✅ NumPy yüklüdür")
except ImportError:
    print("❌ NumPy yüklü deyil, quraşdırılır...")
    os.system("pip install numpy")

try:
    from PIL import Image
    print("✅ Pillow yüklüdür")
except ImportError:
    print("❌ Pillow yüklü deyil, quraşdırılır...")
    os.system("pip install pillow")

print("\n🖼️ Test şəkilləri yaradılır...")
os.system("python create_test_images.py")

print("\n🎯 Proqram işə salınır...")
os.system("python face_replacer.py")