import requests

# The address of your local server
url = "http://127.0.0.1:5000/scrape_reviews"

# The data we want to send (simulating n8n)
payload = {
    "url": "https://google.com/maps/example",
    "platform": "google"
}

# Send the request
try:
    response = requests.post(url, json=payload)

    # Print what came back
    print("Status Code:", response.status_code)
    print("Response from Server:", response.json())
except Exception as e:
    print("Error:", e)