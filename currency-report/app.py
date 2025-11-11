from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "UP"}), 200


@app.route("/quote", methods=["GET"])
def quote():
    from_currency = request.args.get("from")
    to_currency = request.args.get("to")

    if not from_currency or not to_currency:
        return jsonify({"error": "Parâmetros 'from' e 'to' são obrigatórios"}), 400

    # MOCK 
    price = 5.42

    return jsonify({
        "from": from_currency.upper(),
        "to": to_currency.upper(),
        "price": price,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)