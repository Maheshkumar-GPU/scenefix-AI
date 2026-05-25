from fastapi import APIRouter
from pydantic import BaseModel

from ai.image_generate import generate_image
from ai.version_control import get_next_version
from ai.history_manager import add_history
from ai.file_manager import ensure_directories


router = APIRouter()


class GenerateRequest(BaseModel):
    prompt: str


@router.post("/generate")
def generate(data: GenerateRequest):

    ensure_directories()

    version = get_next_version()

    output_path = f"generated/v{version}.png"

    image_path = generate_image(
        data.prompt,
        output_path
    )

    add_history(image_path)

    return {
        "status": "success",
        "image": image_path
    }