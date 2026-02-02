from fastapi import APIRouter, Depends, HTTPException
from house_app.database.models import Property
from house_app.database.schema import PropertyOutSchema, PropertyInputSchema
from house_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


property_router = APIRouter(prefix='/property', tags=['Property'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@property_router.post('/', response_model=PropertyOutSchema)
async def create_property(property: PropertyInputSchema, db: Session = Depends(get_db)):
    property_db = Property(**property.dict())
    db.add(property_db)
    db.commit()
    db.refresh(property_db)
    return PropertyOutSchema


@property_router.get('/', response_model=List[PropertyOutSchema])
async def list_property(db: Session = Depends(get_db)):
    return db.query(Property).all()


@property_router.get('/{property_id}/', response_model=PropertyOutSchema)
async def detail_property(property_id: int, db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id==property_id).first()
    if not property:
        raise HTTPException(status_code=400, detail='no id')
    return property



@property_router.put("/{property_idv}/", response_model=PropertyOutSchema)
async def update_property(property_idv: int, property_data: PropertyInputSchema, db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == property_idv).first()
    if not property:
        raise HTTPException(status_code=400, detail="property not found")

    for key, value in property_data.dict().items():
        setattr(property, key, value)

    db.commit()
    db.refresh(property)
    return property


@property_router.delete("/{property_id}/")
async def delete_property(property_id: int, db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == property_id).first()
    if not property:
        raise HTTPException(status_code=400, detail="property not found")

    db.delete(property)
    db.commit()
    return {"detail": "property deleted successfully"}