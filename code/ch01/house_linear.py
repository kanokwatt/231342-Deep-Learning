import numpy as np, pandas as pd, keras
from keras import layers

df = pd.read_csv("house.csv")
cols = ["size","rooms","income","lat","lon"]
X, y = df[cols].values, df["price"].values
tr, va = slice(0, 360), slice(360, 480)   # Train, Validation
Z = (X - X[tr].mean(0)) / X[tr].std(0)

def train_linear(hidden):
    keras.utils.set_random_seed(0)
    model = keras.Sequential([keras.Input(shape=(5,))])
    for n in hidden:
        model.add(layers.Dense(n))      # ไม่มี activation
    model.add(layers.Dense(1))
    # ลด learning rate จาก 0.01 เหลือ 0.0001 เพื่อให้ค่าลู่เข้า
    lr = keras.optimizers.schedules.ExponentialDecay(
        0.01, decay_steps=10*200, decay_rate=0.01)
    model.compile(keras.optimizers.Adam(lr), "mse")
    model.fit(Z[tr], y[tr], batch_size=36, epochs=200, verbose=0)

    p = model.predict(Z[va], verbose=0)[:, 0]
    print(hidden, "RMSE Val =", round(float(np.mean((p - y[va])**2)**0.5), 2))

    # ยุบทุกชั้นให้เหลือ w และ b ชุดเดียว
    W, b = np.eye(5), np.zeros(5)
    for layer in model.layers:
        k, c = layer.get_weights()
        W, b = W @ k, b @ k + c
    print("w =", W[:, 0].round(3), "b =", b.round(3))

train_linear([32])      # 1 ชั้นซ่อน
train_linear([32, 32])  # 2 ชั้นซ่อน
