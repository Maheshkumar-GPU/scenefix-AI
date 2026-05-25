from PIL import Image


def open_image(image_path):

    image = Image.open(image_path)

    return image


def save_image(image, output_path):

    image.save(output_path)

    return output_path


def resize_image(image, width=512, height=512):

    return image.resize((width, height))