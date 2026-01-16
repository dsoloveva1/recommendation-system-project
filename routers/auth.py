from fastapi import APIRouter, HTTPException, Depends, Request
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal, get_db
from models import User
from schemas import LoginRequest
from templates import templates
from fastapi.responses import HTMLResponse, JSONResponse

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
def root(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(
        User.username == data.username,
        User.password == data.password
    ).first()

    if not db_user:
        return {"success": False, "message": "Username или пароль неверный"}

    response = JSONResponse({
        "success": True,
        "user_id": db_user.id
    })
    response.set_cookie(
        key="user_id",
        value=str(db_user.id),
        httponly=True,
        max_age=60 * 60 * 24 * 7  # 7 дней
    )
    return response