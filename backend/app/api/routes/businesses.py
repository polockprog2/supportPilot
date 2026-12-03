from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Business
from app.schemas.business import BusinessCreate, BusinessRead


router = APIRouter()


@router.post(
    "/businesses",
    response_model=BusinessRead,
    status_code=status.HTTP_201_CREATED,
)
def create_business(
    business_data: BusinessCreate,
    db: Session = Depends(get_db),
) -> Business:
    business = Business(name=business_data.name)
    db.add(business)
    db.commit()
    db.refresh(business)
    return business