from fastapi import FastAPI
from pydantic import BaseModel
from joblib import load
from urlextractor import FeatureExtraction

# Load the Random Forest classifier
RandomForestClassifier_model = load('model.joblib')

# Define your FastAPI app instance
app = FastAPI()

# Create a Pydantic model for your input data
class InputData(BaseModel):
    url: str

# Define a route that accepts HTTP POST requests with JSON data and returns predictions
@app.post("/predict")
def predict(data: InputData):
    # Extract features from input URL
    extractor = FeatureExtraction(data.url)
    features_list = extractor.getFeaturesList()
    
    # Make prediction using the loaded model
    prediction = RandomForestClassifier_model.predict(features_list)[0]

    
    # Map prediction to human-readable label
    prediction_label = "Phishing" if prediction == -1 else "Not Phishing"
    
    # Return the prediction
    return {"prediction": prediction_label}
