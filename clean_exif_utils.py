import os
from PIL import Image

# Input folder - where raw images are
input_folder = "/Volumes/ESD-USB/secure_photos"

# Output folder - where cleaned images should go
output_folder = "/path/to/vision_project/inputs"  # ← CHANGE THIS TO REAL PATH

def clean_exif(image_path, save_path):
    try:
        with Image.open(image_path) as img:
            data = list(img.getdata())
            clean_img = Image.new(img.mode, img.size)
            clean_img.putdata(data)
            clean_img.save(save_path, format="JPEG", quality=85, optimize=True)
        print(f"[✓] Cleaned: {os.path.basename(image_path)}")
    except Exception as e:
        print(f"[!] Error cleaning {image_path}: {e}")

def process_all_images():
    for filename in os.listdir(input_folder):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            src_path = os.path.join(input_folder, filename)
            dest_path = os.path.join(output_folder, filename)
            clean_exif(src_path, dest_path)

if __name__ == "__main__":
    process_all_images()