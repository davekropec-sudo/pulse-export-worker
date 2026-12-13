from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class Event(BaseModel):
    name: str
    props: dict = {}


@router.post("/events")
async def ingest(events: list[Event]):
    return {"accepted": len(events)}
