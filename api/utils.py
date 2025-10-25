import phonenumbers
from phonenumbers import number_type, PhoneNumberType

def analyze_phone_number(number: str):
    try:
        # Parse number assuming it's in the US
        parsed = phonenumbers.parse(number, "US")

        # Validate the number
        if not phonenumbers.is_valid_number(parsed):
            return {"valid": False, "type": None, "message": "Invalid phone number"}

        # Detect phone type
        n_type = number_type(parsed)

        if n_type == PhoneNumberType.MOBILE:
            phone_type = "mobilephone"
        elif n_type == PhoneNumberType.FIXED_LINE:
            phone_type = "landphone"
        elif n_type == PhoneNumberType.FIXED_LINE_OR_MOBILE:
            # ambiguous type (could be either)
            phone_type = "mobilephone"  # optional: default to mobile
        else:
            phone_type = "unknown"

        return {
            "valid": True,
            "type": phone_type
        }

    except Exception as e:
        return {"valid": False, "type": None, "message": str(e)}
