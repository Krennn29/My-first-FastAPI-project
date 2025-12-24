from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from models.tasks import TasksModel
from schemas.tasks import STaskAdd

class TaskRepository:
    @classmethod
    async def add_one(cls, data: STaskAdd, session: AsyncSession):
        task_dict = data.model_dump()
        task = TasksModel(**task_dict)
        session.add(task)
        await session.commit()
        await session.refresh(task)
        return task
    
    @classmethod
    async def get_all(cls, session: AsyncSession):
        query = select(TasksModel)
        result = await session.execute(query)
        tasks_model = result.scalars().all()
        return tasks_model
    
    @classmethod 
    async def find_one(cls, task_id, session: AsyncSession):
        result = await session.execute(select(TasksModel).where(TasksModel.id == task_id))
        task = result.scalars().first()
        return task
    
    @classmethod
    async def delete_one(cls, task_id, session: AsyncSession):
        task = await cls.find_one(task_id, session)
        if task is None:
            return None
        await session.delete(task)
        await session.commit()
        return task

