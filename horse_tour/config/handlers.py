from django.http import JsonResponse


def server_error(request):
    return JsonResponse(
        {
            "error": {
                "code": "internal_server_error",
                "message": "An unexpected server error occurred.",
            }
        },
        status=500,
    )
