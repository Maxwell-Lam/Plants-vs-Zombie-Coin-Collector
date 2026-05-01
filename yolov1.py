# yolov11_train.py
from ultralytics import YOLO
import os
import yaml

# ==========================
# 1️⃣ Dataset paths (absolute)
# ==========================
dataset_dir = r"C:\Users\swash\OneDrive\Desktop\coin\datasets"

train_images = os.path.join(dataset_dir, "train/images")
val_images   = os.path.join(dataset_dir, "valid/images")
test_images  = os.path.join(dataset_dir, "test/images")  # optional

# ==========================
# 2️⃣ Class definitions
# ==========================
class_names = ["silver", "gold", "diamonds"]
num_classes = len(class_names)

# ==========================
# 3️⃣ Create data.yaml
# ==========================
data_yaml = {
    'train': train_images,
    'val': val_images,
    'test': test_images,
    'nc': num_classes,
    'names': class_names
}

yaml_file = os.path.join(dataset_dir, "data.yaml")
with open(yaml_file, 'w') as f:
    yaml.dump(data_yaml, f)

print(f"[INFO] data.yaml created at {yaml_file}")
print(data_yaml)

# ==========================
# 4️⃣ Load YOLOv11 model (small version)
# ==========================
# Options: yolo11n.pt (nano), yolo11s.pt (small), yolo11m.pt (medium), yolo11l.pt (large)
model = YOLO("yolo11s.pt")  # pretrained weights

# ==========================
# 5️⃣ Start training (CPU)
# ==========================
results = model.train(
    data=yaml_file,  # path to data.yaml
    epochs=100,      # adjust epochs as needed
    imgsz=640,       # image size
    batch=16,        # adjust batch for CPU
    device="cpu"     # CPU only
)

print("[INFO] Training complete!")

# ==========================
# 6️⃣ Optional: Test on a single image
# ==========================
# test_image = os.path.join(dataset_dir, "test/images/example.jpg")
# results = model(test_image, conf=0.25)
# results.show()
