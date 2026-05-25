from ultralytics import YOLO


model = YOLO("yolov8n.pt")


def detect_objects(image_path):

    results = model(image_path)

    detected_objects = []

    for result in results:

        boxes = result.boxes

        for box in boxes:

            class_id = int(box.cls[0])

            class_name = model.names[class_id]

            detected_objects.append(class_name)

    return list(set(detected_objects))