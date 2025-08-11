from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load the saved model and label encoders
model = joblib.load('price_prediction_model.pkl')
label_encoders = joblib.load('label_encoders.pkl')

# Function to safely transform unseen labels
def safe_label_transform(encoder, value):
    if value in encoder.classes_:
        return encoder.transform([value])[0]
    else:
        encoder.classes_ = np.append(encoder.classes_, value)
        return encoder.transform([value])[0]

# API route to serve the frontend HTML page
@app.route('/')
def index():
    return render_template('index.html')  # Ensure this matches the file location

# API route for prediction
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        area_type = data['area_type']
        availability = data['availability']
        location = data['location']
        size = data['size']
        society = data['society']
        total_sqft = data['total_sqft']
        bath = data['bath']
        balcony = data['balcony']

        # Convert inputs using label encoders
        area_type_encoded = safe_label_transform(label_encoders['area_type'], area_type)
        availability_encoded = safe_label_transform(label_encoders['availability'], availability)
        location_encoded = safe_label_transform(label_encoders['location'], location)
        size_encoded = safe_label_transform(label_encoders['size'], size)
        society_encoded = safe_label_transform(label_encoders['society'], society)

        input_data = pd.DataFrame([{
            'area_type': area_type_encoded,
            'availability': availability_encoded,
            'location': location_encoded,
            'size': size_encoded,
            'society': society_encoded,
            'total_sqft': total_sqft,
            'bath': bath,
            'balcony': balcony
        }])

        predicted_price = model.predict(input_data)[0]
        return jsonify({'predicted_price': predicted_price * 100000})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
