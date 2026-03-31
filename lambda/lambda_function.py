import json
from typing import Any


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:

    body = {"message": "Hello lambda"}

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
