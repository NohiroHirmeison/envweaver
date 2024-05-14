import base64
import json

SAMPLE_ENV = "eyJBUFAiOiAiZGVtbyIsICJMT0dfTEVWRUwiOiAiaW5mbyJ9"


def load_sample():
    raw = base64.b64decode(SAMPLE_ENV).decode("utf-8")
    return json.loads(raw)


def render():
    data = load_sample()
    return "\n".join(f"{key}={value}" for key, value in sorted(data.items()))
