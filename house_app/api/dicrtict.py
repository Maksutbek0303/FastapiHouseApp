from fastapi import APIRouter, Depends, HTTPException
from house_app.database.models import District
from house_app.database.schema import DistrictOutSchema, DistrictInputSchema
from house_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


district_router = APIRouter(prefix='/district', tags=['District'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@district_router.post('/', response_model=DistrictOutSchema)
async def create_district(district: DistrictInputSchema, db: Session = Depends(get_db)):
    district_db = District(**district.dict())
    db.add(district_db)
    db.commit()
    db.refresh(district_db)
    return DistrictOutSchema


@district_router.get('/', response_model=List[DistrictOutSchema])
async def list_district(db: Session = Depends(get_db)):
    return db.query(District).all()


@district_router.get('/{district_id}/', response_model=DistrictOutSchema)
async def detail_district(district_id: int, db: Session = Depends(get_db)):
    district = db.query(District).filter(District.id==district_id).first()
    if not district:
        raise HTTPException(status_code=400, detail='no id')
    return district



@district_router.put("/{district_id}/", response_model=DistrictOutSchema)
async def update_district(district_id: int, district_data: DistrictInputSchema, db: Session = Depends(get_db)):
    district = db.query(District).filter(District.id == district_id).first()
    if not district:
        raise HTTPException(status_code=400, detail="district not found")

    for key, value in district_data.dict().items():
        setattr(district, key, value)

    db.commit()
    db.refresh(district)
    return district


@district_router.delete("/{district_id}/")
async def delete_district(district_id: int, db: Session = Depends(get_db)):
    district = db.query(District).filter(District.id == district_id).first()
    if not district:
        raise HTTPException(status_code=400, detail="district not found")

    db.delete(district)
    db.commit()
    return {"detail": "district deleted successfully"}