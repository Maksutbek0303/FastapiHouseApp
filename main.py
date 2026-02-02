from fastapi import FastAPI
import uvicorn
from house_app.api import (region, city, dicrtict,
                           property, image, review,
                           auth, predict)
from house_app.admin.setup import setup_admin

house_app = FastAPI(title='booking Project')
house_app.include_router(region.region_router)
house_app.include_router(city.city_router)
house_app.include_router(dicrtict.district_router)
house_app.include_router(property.property_router)
house_app.include_router(image.image_router)
house_app.include_router(review.review_router)
house_app.include_router(auth.auth_router)
house_app.include_router(predict.predict_router)
setup_admin(house_app)


if __name__ == '__main__':
    uvicorn.run(house_app, host='127.0.0.1', port=8000)
