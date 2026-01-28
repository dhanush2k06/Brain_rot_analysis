import numpy as np
from sklearn.ensemble import RandomForestRegressor

# Train simple model on synthetic logic
def train_model():
    X = np.array([
        [6.5,120,1,85,30,5],
        [4.0,40,0,30,90,7],
        [7.2,160,1,110,10,4],
        [3.5,20,0,25,120,8],
        [5.5,90,1,70,45,6]
    ])

    y = np.array([78, 32, 88, 25, 60])  # Brain Rot Scores

    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)
    return model

def predict_brain_rot(model, data):
    score = model.predict([data])[0]
    return round(score, 2)
