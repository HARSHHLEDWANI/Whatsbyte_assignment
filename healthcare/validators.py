from django.core.validators import RegexValidator

phone_validator = RegexValidator(
    regex=r"^\+?[1-9]\d{7,14}$",
    message="Enter a valid phone number: 8-15 digits, optionally starting with +.",
)
