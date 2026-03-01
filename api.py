from fastapi import APIRouter, Request, Form, File, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
def root(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.get("/me", response_class=HTMLResponse)
def profile(request: Request):
    username = "Админ"
    return templates.TemplateResponse(
        "profile.html",
        {
            "request": request,
            "username": username,
            "images": [
                "https://picsum.photos/200/300?random=1",
                "https://picsum.photos/200/300?random=2",
                "https://picsum.photos/200/300?random=3",
                "https://picsum.photos/200/300?random=4",
                "https://picsum.photos/200/300?random=5",
            ]
        }
    )

@router.get("/blur", response_class=HTMLResponse)
def blur_page(request: Request):
    return templates.TemplateResponse("blur.html", {"request": request})

@router.get("/reveal", response_class=HTMLResponse)
def reveal_page(request: Request):
    return templates.TemplateResponse("reveal.html", {"request": request})
@router.post("/register")
def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...)
):
    return RedirectResponse(url="/me", status_code=303)
