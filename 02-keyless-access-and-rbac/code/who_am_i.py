"""Show which identity DefaultAzureCredential picked. Prints claims, never the token."""

import base64
import json

from azure_ai_labs.clients import credential

token = credential().get_token("https://ai.azure.com/.default").token
payload = token.split(".")[1]
claims = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
for name in ("aud", "tid", "oid", "appid", "idtyp"):
    print(f"{name:6} {claims.get(name, '-')}")
