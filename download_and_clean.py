import os
from PIL import Image

# Source and destination folders
usb_folder = "/Volumes/ESD-USB/secure_photos"
project_folder = os.path.dirname(__file__)
inputs_folder = os.path.join(project_folder, "inputs")

def clean_exif(source_path, dest_path):
    try:
        with Image.open(source_path) as img:
            data = list(img.getdata())
            clean_img = Image.new(img.mode, img.size)
            clean_img.putdata(data)
            clean_img.save(dest_path, format="JPEG", quality=85, optimize=True)
        print(f"[✓] Cleaned: {os.path.basename(source_path)}")
    except Exception as e:
        print(f"[!] Failed to clean {source_path}: {e}")

def process_usb_images():
    if not os.path.exists(usb_folder):
        print("[!] USB folder not found.")
        return

    for filename in os.listdir(usb_folder):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            full_path = os.path.join(usb_folder, filename)
            save_path = os.path.join(inputs_folder, filename)
            clean_exif(full_path, save_path)

if __name__ == "__main__":
    process_usb_images()