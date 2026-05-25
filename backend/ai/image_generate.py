from diffusers import StableDiffusionPipeline
import torch
import os

pipe = None


def load_model():
    global pipe

    if pipe is None:

        print("Loading model...")

        pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float32,
            safety_checker=None
        )

        pipe = pipe.to("cuda")

        pipe.enable_attention_slicing()

        print("Model loaded!")

    return pipe


def generate_image(prompt):

    pipe = load_model()

    result = pipe(
        prompt,
        num_inference_steps=10,
        height=512,
        width=512
    )

    image = result.images[0]

    os.makedirs("generated", exist_ok=True)

    image_count = len(os.listdir("generated")) + 1

    filename = f"image_{image_count}.png"

    output_path = os.path.join("generated", filename)

    image.save(output_path)

    return output_path