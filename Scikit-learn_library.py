from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Sample data
X = [[1], [2], [3], [4]]
y = [2, 4, 6, 8]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
prediction = model.predict([[5]])

print("Prediction:", prediction)