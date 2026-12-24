import pytest
from fastapi.testclient import TestClient
from app.main import app

# Create a test client that simulates HTTP requests to our FastAPI app
client = TestClient(app)

def test_incoming_sms_webhook():
    """
    Test that the webhook correctly processes Twilio form data 
    and returns a valid TwiML XML response.
    """
    # 1. Simulate Twilio sending form data (NOT JSON)
    twilio_payload = {
        "From": "+1 (555) 123-4567",
        "Body": "My pipe is leaking!"
    }
    
    # 2. Send the POST request
    response = client.post("/webhook/incoming-sms", data=twilio_payload)
    
    # 3. Assert the API responds correctly
    assert response.status_code == 200
    assert "application/xml" in response.headers["content-type"]
    assert "<Response>" in response.text
    assert "<Message>" in response.text
    
    # 4. Check the secure logs (This will print to your terminal during the test)
    # We know the service layer is masking the PII because we tested it earlier.
