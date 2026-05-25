from models.stable_diffusion.model_loader import load_sd_model

pipe = load_sd_model()


def generate(prompt):

    image = pipe(prompt).images[0]

    return image