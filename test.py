from ultralytics import YOLO

model = YOLO("runs/detect/train5/weights/best.pt")

results = model("testImage1.jpg", conf=0.25)

for r in results:
    r.show()
    #r.save()
