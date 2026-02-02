from fastapi import APIRouter
from house_app.database.schema import HousePredictSchema
import joblib

predict_router = APIRouter(prefix='/predict', tags=['Predict Price'])

scaler = joblib.load('scaler (2).pkl')
model = joblib.load('model (1).pkl')

@predict_router.post('/')
async def predict_price(house: HousePredictSchema):
    house_dict = house.dict()

    new_nei = house_dict.pop('Neighborhood')
    neighborhood1_0 = [
        1 if new_nei == 'Blueste' else 0,
        1 if new_nei == 'BrDale' else 0,
        1 if new_nei == 'BrkSide' else 0,
        1 if new_nei == 'ClearCr' else 0,
        1 if new_nei == 'CollgCr' else 0,
        1 if new_nei == 'Crawfor' else 0,
        1 if new_nei == 'Edwards' else 0,
        1 if new_nei == 'Gilbert' else 0,
        1 if new_nei == 'IDOTRR' else 0,
        1 if new_nei == 'MeadowV' else 0,
        1 if new_nei == 'Mitchel' else 0,
        1 if new_nei == 'NAmes' else 0,
        1 if new_nei == 'NPkVill' else 0,
        1 if new_nei == 'NWAmes' else 0,
        1 if new_nei == 'NoRidge' else 0,
        1 if new_nei == 'NridgHt' else 0,
        1 if new_nei == 'OldTown' else 0,
        1 if new_nei == 'SWISU' else 0,
        1 if new_nei == 'Sawyer' else 0,
        1 if new_nei == 'SawyerW' else 0,
        1 if new_nei == 'Somerst' else 0,
        1 if new_nei == 'StoneBr' else 0,
        1 if new_nei == 'Timber' else 0,
        1 if new_nei == 'Veenker' else 0
    ]


    features = list(house_dict.values()) + neighborhood1_0
    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)[0]
    return {'Price': round(pred)}


