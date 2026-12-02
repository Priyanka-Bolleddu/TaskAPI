import json


def get_request_body(data):

    return json.dumps(
        data,
        sort_keys=True
    )