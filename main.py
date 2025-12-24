import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

from routers.tasks import router as tasks_router
from database import engine, Model
from models.tasks import TasksModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
        print("База данных готова к работе")
    
    yield  # В этой точке приложение начинает принимать запросы
    
    await engine.dispose()
    print("Соединение с БД закрыто. Выключение сервера.")

app = FastAPI(lifespan=lifespan)

app.include_router(tasks_router)

@app.get('/')
async def root():
    return {"message": "Hello"}

if __name__ == '__main__':
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)
