from rest_framework.exceptions import APIException

class InsufficientRewardPoints(APIException):
    status_code = 400
    default_detail = "Insufficient reward points"
    default_code = "insufficient_points"

class InvalidRewardPoints(APIException):
    status_code = 400
    default_detail = "Points must be greater than zero."
    default_code = "invalid_points"