def validate_control_status(status):
    allowed_statuses = [
        "Implemented",
        "Partially Implemented",
        "Not Implemented",
 ]
    return status in allowed_statuses