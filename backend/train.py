# train.py
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import joblib

# generate synthetic data: y = 3*x1 + 2*x2 + noise
rng = np.random.default_rng(42)
X = rng.normal(size=(200, 2))
y = 3 * X[:, 0] + 2 * X[:, 1] + 0.5 * rng.normal(size=200)

scaler = StandardScaler().fit(X)
Xs = scaler.transform(X)

model = LinearRegression().fit(Xs, y)

# save artifacts
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Saved model.pkl and scaler.pkl")
