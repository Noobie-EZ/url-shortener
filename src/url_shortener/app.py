import os

from flask import Flask, jsonify, redirect, request

from .store import LINKS, make_code


def create_app() -> Flask:
    app = Flask(__name__)

    @app.post("/links")
    def create_link():
        payload = request.get_json(force=True)
        code = make_code()
        LINKS[code] = {"code": code, "url": str(payload["url"]), "clicks": 0}
        return jsonify(LINKS[code]), 201

    @app.get("/<code>")
    def open_link(code: str):
        link = LINKS[code]
        link["clicks"] += 1
        return redirect(link["url"], code=302)

    @app.get("/links/<code>")
    def get_stats(code: str):
        return jsonify(LINKS[code])

    return app


if __name__ == "__main__":
    create_app().run(port=int(os.getenv("APP_PORT", "8107")))
