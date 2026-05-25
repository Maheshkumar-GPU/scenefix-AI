from PIL import Image
import os


def remove_object(image_path, output_path):

    image = Image.open(image_path)

    # Placeholder simple edit
    # Real inpainting added later

    image.save(output_path)

    return output_path