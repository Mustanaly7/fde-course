from fastapi import APIRouter, status

from .. import crud
from ..dependencies import SessionDep
from ..models import Category, CategoryCreate

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("")
def list_categories(session: SessionDep) -> list[Category]:
    return crud.list_categories(session)

@router.post("", response_model=Category, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate, session: SessionDep) -> Category:
    return crud.create_category(session, payload)