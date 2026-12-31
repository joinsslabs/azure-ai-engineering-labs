"""Call the model through the gateway until the token limit answers with 429.

Needs GATEWAY_URL and GATEWAY_KEY (an API Management subscription key).
"""

import os

import httpx

url = os.environ["GATEWAY_URL"].rstrip("/") + "/responses"
headers = {"api-key": os.environ["GATEWAY_KEY"]}
body = {
    "model": "chat",
    "input": "Write 300 words about why shared services need rate limits.",
    "store": False,
}

with httpx.Client(timeout=120) as client:
    for attempt in range(1, 16):
        response = client.post(url, headers=headers, json=body)
        remaining = response.headers.get("x-remaining-tokens", "-")
        print(f"{attempt:2} HTTP {response.status_code}, tokens left this minute: {remaining}")
        if response.status_code == 429:
            print(f"Limited. Retry after {response.headers.get('retry-after', '?')} seconds.")
            break
        response.raise_for_status()
    else:
        raise SystemExit("The limit was never reached. Check the policy.")
