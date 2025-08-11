import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import joblib

# Step 1: Load your data
# Replace 'your_dataset.csv' with your actual dataset file path
data = pd.read_csv('bengaluru_house_prices-checkpoint.csv')

# Step 2: Data preprocessing
# Encode categorical variables like `area_type`, `availability`, `location`, `size`, `society`
categorical_columns = ['area_type', 'availability', 'location', 'size', 'society']
label_encoders = {}

for col in categorical_columns:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col].astype(str))
    label_encoders[col] = le

# Handle missing values
data.fillna(0, inplace=True)

# Convert `total_sqft` to a numeric format
def convert_to_numeric(x):
    try:
        if '-' in str(x):
            nums = list(map(float, x.split('-')))
            return sum(nums) / len(nums)
        return float(x)
    except:
        return 0  # Default value for unprocessable cases

data['total_sqft'] = data['total_sqft'].apply(convert_to_numeric)

# Step 3: Feature selection
X = data[['area_type', 'availability', 'location', 'size', 'society', 'total_sqft', 'bath', 'balcony']]
y = data['price']

# Step 4: Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 5: Train the model
model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)

# Step 6: Evaluate the model
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Save the model and label encoders
joblib.dump(model, 'price_prediction_model.pkl')
joblib.dump(label_encoders, 'label_encoders.pkl')

# Step 7: Making predictions with unseen labels handled
def safe_label_transform(encoder, value):
    if value in encoder.classes_:
        return encoder.transform([value])[0]
    else:
        # Add the new value temporarily to the encoder's classes for consistent fallback
        encoder.classes_ = np.append(encoder.classes_, value)
        return encoder.transform([value])[0]

# Example input for prediction
new_input = pd.DataFrame({
    'area_type': [safe_label_transform(label_encoders['area_type'], 'Super built-up Area')],
    'availability': [safe_label_transform(label_encoders['availability'], 'Ready To Move')],
    'location': [safe_label_transform(label_encoders['location'], 'Whitefield')],
    'size': [safe_label_transform(label_encoders['size'], '3 BHK')],
    'society': [safe_label_transform(label_encoders['society'], 'Society Name')],
    'total_sqft': [1500],
    'bath': [3],
    'balcony': [2]
})

# Predict the price
predicted_price = model.predict(new_input)
print(f"Predicted Price: {predicted_price[0]}")
