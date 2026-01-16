from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import get_db
from models import Purchase, Kit
from templates import templates
from fastapi.responses import HTMLResponse
from sqlalchemy import func, desc

router = APIRouter()

@router.get("/purchases/{user_id}")
def purchases_page(
    request: Request,
    user_id: int,
    db: Session = Depends(get_db)
):
    # Проверка авторизации
    user_cookie = request.cookies.get("user_id")
    if user_cookie is None or str(user_id) != user_cookie:
        return HTMLResponse("Unauthorized", status_code=403)

    purchases = (
        db.query(
            Kit.kit_id.label("kit_id"),
            Kit.name.label("kit_name"),
            func.count(Purchase.id).label("purchase_count"),
            func.sum(Purchase.quantity).label("total_quantity")
        )
        .join(Kit, Purchase.kit_id == Kit.kit_id)
        .filter(Purchase.school_id == user_id)
        .group_by(Kit.kit_id, Kit.name)
        .order_by(desc(func.count(Purchase.id)))  # сортировка по убыванию
        .all()
    )

    return templates.TemplateResponse(
        "purchases.html",
        {
            "request": request,
            "user_id": user_id,
            "purchases": purchases
        }
    )
