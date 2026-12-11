import argparse
import urllib.request

from flask import Flask, Response, request

app = Flask(__name__)
app.add_url_rule("/health", "health", lambda: "ok")


@app.get("/preview")
def preview():
    target = request.args.get("url", "")
    try:
        with urllib.request.urlopen(target, timeout=3) as resp:
            body = resp.read(512).decode("utf-8", "replace")
    except (OSError, ValueError):
        return Response("fetch failed", 502, mimetype="text/plain")
    return Response(body, 200, mimetype="text/plain")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    app.run(host="0.0.0.0", port=args.port)
