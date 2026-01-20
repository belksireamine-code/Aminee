from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Sample data for visualization
data = [
    {"name": "January", "value": 30},
    {"name": "February", "value": 45},
    {"name": "March", "value": 60},
    {"name": "April", "value": 75},
    {"name": "May", "value": 90},
    {"name": "June", "value": 85},
    {"name": "July", "value": 95},
    {"name": "August", "value": 88},
]

@app.route('/api/data', methods=['GET'])
def get_data():
    """Return sample data for the dashboard"""
    return jsonify(data)

@app.route('/')
def home():
    """Serve the dashboard"""
    return "Dashboard API is running! Visit /api/data for data"

if __name__ == '__main__':
    app.run(debug=True, port=5000)
