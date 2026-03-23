from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from config import settings
import api
from core import task_manager

app = FastAPI(title="Media-Sync", description="多平台内容发布 API")
templates = Jinja2Templates(directory="templates")

app.include_router(api.router)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    tasks = task_manager.list_tasks()
    return templates.TemplateResponse("index.html", {"request": request, "tasks": tasks})

@app.get("/tasks/{task_id}", response_class=HTMLResponse)
async def task_detail(request: Request, task_id: str):
    task = task_manager.get_task(task_id)
    if not task:
        return HTMLResponse(content="Task not found", status_code=404)
    return templates.TemplateResponse("task_detail.html", {"request": request, "task": task})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host=settings.host, port=settings.port, reload=settings.debug)
