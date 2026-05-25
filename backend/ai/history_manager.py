from ai.scene_memory import (
    load_memory,
    save_memory
)


def add_history(image_path):

    data = load_memory()

    if "history" not in data:
        data["history"] = []

    data["history"].append(image_path)

    save_memory(data)


def get_history():

    data = load_memory()

    return data.get("history", [])