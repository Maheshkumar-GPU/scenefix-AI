from fastapi import APIRouter
from pydantic import BaseModel

from ai.image_edit import remove_object
from ai.version_control import get_next_version
from ai.history_manager import add_history


router = APIRouter()


class EditRequest(BaseModel):
    image_path: str
    instruction: str


@router.post("/edit")
def edit(data: EditRequest):

    version = get_next_version()

    output_path = f"generated/v{version}.png"

    edited_image = remove_object(
        data.image_path,
        output_path
    )

    add_history(edited_image)

    return {
        "status": "success",
        "edited_image": edited_image
    }