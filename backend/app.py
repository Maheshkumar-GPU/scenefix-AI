from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from ai.image_generate import generate_image

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# STATIC IMAGE FOLDER
app.mount("/generated", StaticFiles(directory="generated"), name="generated")


class PromptRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {"message": "SceneFix-AI Running"}


@app.post("/generate")
def generate(data: PromptRequest):

    image_path = generate_image(data.prompt)

    filename = image_path.replace("\\", "/")

    return {
        "status": "success",
        "image_url": f"http://127.0.0.1:8001/{filename}"
    }