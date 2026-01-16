from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import pickle
import numpy as np
from templates import templates
from database import get_db
from models import Kit
from fastapi.responses import HTMLResponse

router = APIRouter()

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "lightfm_model.pkl"), "rb") as f:
    model = pickle.load(f)

with open(os.path.join(BASE_DIR, "user_mapping.pkl"), "rb") as f:
    user_mapping = pickle.load(f)

with open(os.path.join(BASE_DIR, "item_mapping.pkl"), "rb") as f:
    item_mapping = pickle.load(f)


reverse_item_mapping = {v: k for k, v in item_mapping.items()}

@router.get("/kits/{user_id}")
def kits_page(
    request: Request,
    user_id: int,
    db: Session = Depends(get_db),
    top_n: int = 10
):
    # Проверка авторизации
    user_cookie = request.cookies.get("user_id")
    if user_cookie is None or str(user_id) != user_cookie:
        return HTMLResponse("Unauthorized", status_code=403)

    all_kits = db.query(Kit).all()

    if user_id not in user_mapping:
        recommended_kits = []
    else:
        user_index = user_mapping[user_id]
        all_item_indices = np.arange(len(item_mapping))
        scores = model.predict(user_index, all_item_indices)

        top_n = min(top_n, len(item_mapping))
        top_indices = np.argsort(-scores)[:top_n]
        top_item_ids = [int(reverse_item_mapping[i]) for i in top_indices]

        recommended_kits = db.query(Kit).filter(
            Kit.kit_id.in_(top_item_ids)
        ).all()

    return templates.TemplateResponse(
        "kits.html",
        {
            "request": request,
            "all_kits": all_kits,
            "recommended_kits": recommended_kits,
            "user_id": user_id
        }
    )
