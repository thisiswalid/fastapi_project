from fastapi import APIRouter, Depends, HTTPException
from app.schema.schema import UserProfileResponse, UserRegistration
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.database import get_db
from app.model.model import UserDB
from app.config.config import hash_password


router = APIRouter()

@router.post("/register", response_model=UserProfileResponse)
async def register(request: UserRegistration,db:AsyncSession=Depends(get_db)):
    new_user =UserDB(
        first_name = request.first_name.strip(),
        last_name = request.last_name.strip(),
        email = request.email.strip(),
        phone = request.phone.strip(),
        password = hash_password(request.password)
    )
    db.add(new_user)
    try:
        db.commit()
        await db.refresh(new_user)
    except:
        await db.rollback()
        raise HTTPException(status_code=400, detail="Internal Server Error")

    return UserProfileResponse(
        id = new_user.id,
        first_name = new_user.first_name,
        last_name = new_user.last_name,
        email = new_user.email,
        phone = new_user.phone,
        created_at = new_user.created_at,
        updated_at = new_user.updated_at
    )