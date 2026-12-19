
import json
import time
import random

from googleapiclient.errors import HttpError


def execute_with_retry(request, max_retries=5):

    for attempt in range(max_retries + 1):

        try:
            return request.execute()

        except HttpError as error:

            status = error.resp.status

            try:
                error_data = json.loads(
                    error.content.decode("utf-8")
                )

                reasons = [
                    item.get("reason")
                    for item in error_data.get(
                        "error", {}
                    ).get("errors", [])
                ]

            except (ValueError, AttributeError):
                reasons = []

            retryable = (
                status in (429, 500, 503)
                or (
                    status == 403
                    and any(
                        reason in (
                            "rateLimitExceeded",
                            "userRateLimitExceeded"
                        )
                        for reason in reasons
                    )
                )
            )

            if not retryable or attempt == max_retries:
                raise

            wait_time = min(60, 5 * (2 ** attempt))
            wait_time += random.uniform(0, 1)

            print(
                f"Gmail rate limit/server error. "
                f"Retrying in {wait_time:.1f} seconds..."
            )
 
            time.sleep(wait_time)
