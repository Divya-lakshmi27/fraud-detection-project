from sklearn.ensemble import IsolationForest
import numpy as np

model = IsolationForest(contamination=0.1)

data = np.array([[100], [200], [300], [1000], [5000]])
model.fit(data)

def predict_fraud(amount):
    prediction = model.predict([[amount]])
    return "Fraud" if prediction[0] == -1 else "Safe"
