
from contextlib import closing

from flask import (
    Blueprint,
    current_app,
    jsonify,
    request,
)

from .database import get_connection


api = Blueprint("api", __name__)


@api.get("/")
def index():
    return jsonify({
        "service": "Northstar Digital Banking",
        "description": "Transaction API reference implementation",
        "environment": "Synthetic demonstration",
        "version": "1.0.0"
    })


@api.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "transaction-api"
    })


@api.get("/api/transactions")
def list_transactions():
    category = request.args.get("category")

    with closing(
        get_connection(current_app.config["DATABASE"])
    ) as connection:

        if category is not None:
            rows = connection.execute(
                """
                SELECT * FROM transactions
                WHERE category = ?
                ORDER BY id
                """,
                (category,)
            ).fetchall()

        else:
            rows = connection.execute(
                """
                SELECT * FROM transactions
                ORDER BY id
                """
            ).fetchall()

    transactions = [dict(row) for row in rows]

    return jsonify({
        "count": len(transactions),
        "transactions": transactions
    })


@api.get("/api/transactions/search")
def search_transactions():
    merchant = request.args.get("merchant", "").strip()

    if not merchant:
        return jsonify({
            "error": "Merchant search term is required"
        }), 400

    with closing(
        get_connection(current_app.config["DATABASE"])
    ) as connection:

        query = (
            f"SELECT * FROM transactions "
            f"WHERE merchant LIKE '%{merchant}%' "
            f"ORDER BY id"
        )

        rows = connection.execute(query).fetchall()

    transactions = [dict(row) for row in rows]

    return jsonify({
        "count": len(transactions),
        "transactions": transactions
    })
