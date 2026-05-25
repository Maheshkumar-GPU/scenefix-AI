from fastapi import APIRouter

from ai.history_manager import get_history


router = APIRouter()


@router.get("/history")
def history():

    data = get_history()

    return {
        "history": data
    }