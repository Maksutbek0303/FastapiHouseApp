from fastapi import APIRouter, Depends, HTTPException
from house_app.database.models import Image
from house_app.database.schema import ImageOutSchema, ImageInputSchema
from house_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


image_router = APIRouter(prefix='/image', tags=['Image'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@image_router.post('/', response_model=ImageOutSchema)
async def create_image(image: ImageInputSchema, db: Session = Depends(get_db)):
    image_db = Image(**image.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return ImageOutSchema


@image_router.get('/', response_model=List[ImageOutSchema])
async def list_image(db: Session = Depends(get_db)):
    return db.query(Image).all()


@image_router.get('/{image_id}/', response_model=ImageOutSchema)
async def detail_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id==image_id).first()
    if not image:
        raise HTTPException(status_code=400, detail='no id')
    return image



@image_router.put("/{image_id}/", response_model=ImageOutSchema)
async def update_image(image_id: int, image_data: ImageInputSchema, db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=400, detail="image not found")

    for key, value in image_data.dict().items():
        setattr(image, key, value)

    db.commit()
    db.refresh(image)
    return image


@image_router.delete("/{image_id}/")
async def delete_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=400, detail="image not found")

    db.delete(image)
    db.commit()
    return {"detail": "image deleted successfully"}