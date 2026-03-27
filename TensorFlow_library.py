import tensorflow as tf
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense

# Create model
model = Sequential([
    Dense(10, activation='relu', input_shape=(1,)),
    Dense(1)
])

# Compile
model.compile(optimizer='adam', loss='mse')

# Data
X = [1, 2, 3, 4]
y = [2, 4, 6, 8]

# Train
model.fit(X, y, epochs=100, verbose=0)

# Predict
print("Prediction:", model.predict([5]))