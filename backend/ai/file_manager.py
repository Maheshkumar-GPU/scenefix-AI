import os


def ensure_directories():

    folders = [
        "generated",
        "generated/masks"
    ]

    for folder in folders:

        if not os.path.exists(folder):
            os.makedirs(folder)