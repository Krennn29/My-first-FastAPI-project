from fastapi import APIRouter, HTTPException, status

from database import SessionDep
from schemas.tasks import STask, STaskAdd
from repository import TaskRepository


router = APIRouter(prefix="/tasks", tags=["Задачи"])

@router.get("/{task_id:int}", response_model=STask)
async def get_task(task_id: int, session: SessionDep):
    task = await TaskRepository.find_one(task_id, session)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Задача с ID {task_id} не найдена")
    return task

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_task(task: STaskAdd, session: SessionDep) -> STask:
    task_model = await TaskRepository.add_one(task, session)
    return task_model


@router.delete("/{task_id:int}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, session: SessionDep):
    task = await TaskRepository.delete_one(task_id, session)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Запись не найдена")

@router.get("/all", response_model=list[STask])
async def get_all_db(session: SessionDep):
    return await TaskRepository.get_all(session) 