
from contextlib import closing
import sqlite3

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
    merchant = request.args.get("merchant", "")

    if not merchant.strip():
        return jsonify({
            "error": "Merchant search term is required"
        }), 400

    connection = sqlite3.connect(
        current_app.config["DATABASE"]
    )

    connection.row_factory = sqlite3.Row

    try:
        cursor = connection.cursor()

        query = (
            "SELECT * FROM transactions "
            "WHERE merchant LIKE ? "
            "ORDER BY id"
        )

        merchant_pattern = f"%{merchant}%"

        cursor.execute(query, (merchant_pattern,))

        transactions = [
            dict(row) for row in cursor.fetchall()
        ]

        return jsonify({
            "count": len(transactions),
            "transactions": transactions
        })

    finally:
        connection.close()

