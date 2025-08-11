document.getElementById('predictForm').addEventListener('submit', function(event) {
    event.preventDefault();

    // Gather input data
    const data = {
        area_type: document.getElementById('area_type').value,
        availability: document.getElementById('availability').value,
        location: document.getElementById('location').value,
        size: document.getElementById('size').value,
        society: document.getElementById('society').value,
        total_sqft: document.getElementById('total_sqft').value,
        bath: document.getElementById('bath').value,
        balcony: document.getElementById('balcony').value
    };

    // Make API request
    fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        if (result.predicted_price) {
            // Display the predicted price
            document.getElementById('result').innerHTML = `Predicted Price: ₹${result.predicted_price.toFixed(2)}`;
        } else if (result.error) {
            document.getElementById('result').innerHTML = `Error: ${result.error}`;
        }
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('result').innerHTML = 'An error occurred. Please try again later.';
    });
});
