from rest_framework.exceptions import APIException


class BadGatewayError(APIException):
    status_code = 502
    default_detail = "An upstream service returned an invalid response."
    default_code = "bad_gateway"
