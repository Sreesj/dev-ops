from flask import Flask, jsonify

app = Flask(__name__)


def add(a: int, b: int) -> int:
    return a + b


@app.get("/")
def index():
    return jsonify(message="Hello from the DevOps lab!")


@app.get("/health")
def health():
    # Load balancers and monitors poll this to know the app is alive.
    return jsonify(status="ok")


@app.get("/add/<int:a>/<int:b>")
def add_route(a, b):
    return jsonify(result=add(a, b))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
