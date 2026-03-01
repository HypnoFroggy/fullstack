from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import api

app = FastAPI(title="Photo Gallery App")

# Подключаем статические файлы (для CSS, JS, изображений)
app.mount("/templates", StaticFiles(directory="templates"), name="templates")

# Подключаем шаблоны
templates = Jinja2Templates(directory="templates")

# Подключаем роутер
app.include_router(api.router)

