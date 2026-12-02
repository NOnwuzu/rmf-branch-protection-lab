def validate_control_status(status):
    """Validate a control status against approved values."""

    allowed_statuses = [
        "Implemented",
        "Partially Implemented",
        "Not Implemented",
    ]

    return status in allowed_statuses
