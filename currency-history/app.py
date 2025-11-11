from flask import Flask, request, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "UP"}), 200


@app.route("/history", methods=["GET"])
def history():
    from_currency = request.args.get("from")
    to_currency = request.args.get("to")

    if not from_currency or not to_currency:
        return jsonify({"error": "Parâmetros 'from' e 'to' são obrigatórios"}), 400

    # MOCK 
    now = datetime.utcnow()
    values = [
        {"timestamp": (now - timedelta(minutes=30)).isoformat() + "Z", "price": 5.42},
        {"timestamp": (now - timedelta(minutes=20)).isoformat() + "Z", "price": 5.47},
        {"timestamp": (now - timedelta(minutes=10)).isoformat() + "Z", "price": 5.45},
    ]

    return jsonify({
        "from": from_currency.upper(),
        "to": to_currency.upper(),
        "values": values
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)