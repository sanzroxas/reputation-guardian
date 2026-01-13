from flask import Flask, request, jsonify

# Initialize the application
app = Flask(__name__)


# 1. Create the Homepage (Just to check if it works)
@app.route('/', methods=['GET'])
def home():
    return "The Reputation Guardian Scraper is ALIVE!", 200


# 2. Create the 'Scrape' Endpoint (This is what n8n will hit)
@app.route('/scrape_reviews', methods=['POST'])
def scrape_reviews():
    # Get the data sent by n8n
    data = request.get_json()

    # Check if a URL was actually sent
    if not data or 'url' not in data:
        return jsonify({"error": "No URL provided"}), 400

    target_url = data['url']
    platform = data.get('platform', 'unknown')

    print(f"Received request to scrape: {target_url} on {platform}")

    # --- THIS IS WHERE THE SCRAPING LOGIC WILL GO LATER ---
    # For now, we return FAKE data to prove the connection works.

    mock_reviews = [
        {
            "author": "John Doe",
            "text": "Great service! I loved the coffee.",
            "rating": 5,
            "id": "review_123"
        },
        {
            "author": "Angry Karen",
            "text": "Too loud, and the wifi was slow.",
            "rating": 2,
            "id": "review_456"
        }
    ]
    # ------------------------------------------------------

    # Send the list back to n8n as JSON
    return jsonify(mock_reviews), 200


# Run the server locally on port 5000
if __name__ == '__main__':
    app.run(debug=True, port=5000)