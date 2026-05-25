from ultralytics import YOLO

model = YOLO("yolov8n.pt")


def detect(image_path):

    results = model(image_path)

    detected = []

    for result in results:

        boxes = result.boxes

        for box in boxes:

            class_id = int(box.cls[0])

            class_name = model.names[class_id]

            detected.append(class_name)

    return list(set(detected))