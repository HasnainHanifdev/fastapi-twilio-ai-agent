import pytest
# Import the functions we want to test from our security layer
from app.core.security import mask_phone_number, mask_message_content

# --- Test 1: Standard Phone Number ---
def test_mask_standard_phone_number():
    """Test that a standard international phone number is masked correctly."""
    result = mask_phone_number("+1 (555) 123-4567")
    assert result == "***-***-4567"

# --- Test 2: Messy Phone Number (No formatting) ---
def test_mask_messy_phone_number():
    """Test that a phone number without spaces or dashes is still masked."""
    result = mask_phone_number("5559876543")
    assert result == "***-***-6543"

# --- Test 3: Empty or Missing Data ---
def test_mask_missing_phone_number():
    """Test that the function doesn't crash if data is missing."""
    assert mask_phone_number(None) == "Unknown"
    assert mask_phone_number("") == "Unknown"

# --- Test 4: Message Content Truncation ---
def test_mask_long_message():
    """Test that long messages are truncated to prevent log flooding."""
    long_msg = "This is a very long message that should be truncated for security."
    result = mask_message_content(long_msg)
    assert "... [REDACTED]" in result
    assert len(result) < len(long_msg)

# --- Test 5: Empty Message ---
def test_mask_empty_message():
    """Test handling of empty messages."""
    assert mask_message_content(None) == "No message"
    assert mask_message_content("") == "No message"
