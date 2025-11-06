from fastapi import APIRouter, HTTPException, status
from app.repositories.observation_repository import ObservationRepository
from app.schemas.observations import Observation, ObservationCreate, ObservationUpdate

router = APIRouter(prefix="/observations", tags=["observations"])
repo = ObservationRepository()


@router.post("/", response_model=Observation, status_code=status.HTTP_201_CREATED)
async def create_observation(payload: ObservationCreate):
    data = await repo.create(payload)
    return data


@router.get("/", response_model=list[Observation])
async def list_observations():
    return await repo.get_all()


@router.get("/{observation_id}", response_model=Observation)
async def get_observation(observation_id: int):
    data = await repo.get_by_id(observation_id)
    if data is None:
        raise HTTPException(status_code=404, detail="Observation not found")
    return data


@router.put("/{observation_id}", response_model=Observation)
async def update_observation(observation_id: int, payload: ObservationUpdate):
    data = await repo.update(observation_id, payload)
    if data is None:
        raise HTTPException(status_code=404, detail="Observation not found")
    return data


@router.delete("/{observation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_observation(observation_id: int):
    ok = await repo.delete(observation_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Observation not found")
    return None
