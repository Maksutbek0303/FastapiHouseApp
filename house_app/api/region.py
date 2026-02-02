from fastapi import APIRouter, Depends, HTTPException
from house_app.database.models import Region
from house_app.database.schema import RegionOutSchema, RegionInputSchema
from house_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


region_router = APIRouter(prefix='/region', tags=['Region'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@region_router.post('/', response_model=RegionOutSchema)
async def create_region(region: RegionInputSchema, db: Session = Depends(get_db)):
    region_db = Region(**region.dict())
    db.add(region_db)
    db.commit()
    db.refresh(region_db)
    return region_db

@region_router.get('/', response_model=List[RegionOutSchema])
async def list_region(db: Session = Depends(get_db)):
    return db.query(Region).all()


@region_router.get('/{region_id}/', response_model=RegionOutSchema)
async def detail_region(region_id: int, db: Session = Depends(get_db)):
    region = db.query(Region).filter(Region.id==region_id).first()
    if not region:
        raise HTTPException(status_code=400, detail='no id')
    return region



@region_router.put("/{region_id}/", response_model=RegionOutSchema)
async def update_region(region_id: int, region_data: RegionInputSchema, db: Session = Depends(get_db)):
    region = db.query(Region).filter(Region.id == region_id).first()
    if not region:
        raise HTTPException(status_code=400, detail="Region not found")

    for key, value in region_data.dict().items():
        setattr(region, key, value)

    db.commit()
    db.refresh(region)
    return region


@region_router.delete("/{region_id}/")
async def delete_region(region_id: int, db: Session = Depends(get_db)):
    region = db.query(Region).filter(Region.id == region_id).first()
    if not region:
        raise HTTPException(status_code=400, detail="region not found")

    db.delete(region)
    db.commit()
    return {"detail": "region deleted successfully"}