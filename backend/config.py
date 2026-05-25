import os

# Project Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GENERATED_FOLDER = os.path.join(BASE_DIR, "generated")
MODEL_FOLDER = os.path.join(BASE_DIR, "models")

# Ollama
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "mistral"

# Stable Diffusion
SD_MODEL_NAME = "runwayml/stable-diffusion-v1-5"

# Image Settings
IMAGE_WIDTH = 512
IMAGE_HEIGHT = 512

# Version Settings
MAX_HISTORY = 20