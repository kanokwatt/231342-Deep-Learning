import numpy as np, pandas as pd, keras
from keras import layers

df = pd.read_csv("house.csv")
cols = ["size","rooms","income","lat","lon"]
X, y = df[cols].values, df["price"].values
tr = slice(0, 360)     # Train
va = slice(360, 480)   # Validation
te = slice(480, 600)   # Test
Z = (X - X[tr].mean(0)) / X[tr].std(0)

def rmse(p, s):
    return np.mean((p[s] - y[s])**2)**0.5

# 1) Multiple Linear Regression
A = np.c_[Z, np.ones(len(Z))]
w = np.linalg.lstsq(A[tr], y[tr])[0]
print("MLR val", rmse(A @ w, va))

def train(hidden):
    keras.utils.set_random_seed(0)
    model = keras.Sequential(
        [keras.Input(shape=(5,))])
    for n in hidden:
        model.add(layers.Dense(n, activation="relu"))
    model.add(layers.Dense(1))
    model.compile(keras.optimizers.Adam(0.01), "mse")
    model.fit(Z[tr], y[tr], batch_size=36,
              epochs=200, verbose=0)
    p = model.predict(Z, verbose=0)[:, 0]
    print(hidden, "val", rmse(p, va))
    return p

train([]); train([32])
p = train([32, 32])         # Val ดีที่สุด
print("test", rmse(p, te))  # ใช้ Test ตอนท้าย
