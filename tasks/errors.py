from rest_framework.response import Response


def error_response(
    code,
    message,
    details,
    status_code
):
    return Response(
        {
            "error": {
                "code": str(code),
                "message": str(message),
                "details": details
            }
        },
        status=status_code
    )


def serializer_errors(errors):

    details = []

    for field, messages in errors.items():

        for message in messages:

            details.append(
                {
                    "field": field,
                    "issue": str(message)
                }
            )

    return details