import os


GENERATED_FOLDER = "generated"


def get_next_version():

    if not os.path.exists(GENERATED_FOLDER):
        os.makedirs(GENERATED_FOLDER)

    files = os.listdir(GENERATED_FOLDER)

    versions = []

    for file in files:

        if file.startswith("v") and file.endswith(".png"):

            version = file.replace(
                "v",
                ""
            ).replace(
                ".png",
                ""
            )

            versions.append(int(version))

    if not versions:
        return 1

    return max(versions) + 1