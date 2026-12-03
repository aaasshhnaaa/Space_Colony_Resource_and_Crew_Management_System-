from flask import Flask, jsonify, request
from flask_cors import CORS
from database import get_connection
from decimal import Decimal
from datetime import date, datetime

app = Flask(__name__)
CORS(app)

# Only allow access to our project tables
ALLOWED_TABLES = {
    "planets",
    "colonies",
    "crew_members",
    "missions",
    "resources",
    "colony_inventory",
    "supply_deliveries",
    "equipment",
    "research_projects",
    "crew_assignments"
}


# Convert database values into JSON-friendly values
def make_json_safe(data):
    if isinstance(data, list):
        return [make_json_safe(item) for item in data]

    if isinstance(data, dict):
        return {
            key: make_json_safe(value)
            for key, value in data.items()
        }

    if isinstance(data, Decimal):
        return float(data)

    if isinstance(data, (date, datetime)):
        return data.isoformat()

    if isinstance(data, bytes):
        return data.decode("utf-8", errors="replace")

    return data


# Common database reading function
def fetch_data(query, values=None):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(query, values or ())
        result = cursor.fetchall()

        return make_json_safe(result)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "ORBITX Space Colony Platform is running!",
        "status": "online"
    })


# Database connection check
@app.route("/api/health")
def health():
    try:
        connection = get_connection()
        connection.close()

        return jsonify({
            "status": "connected",
            "database": "MySQL"
        })

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500


# Dashboard statistics
@app.route("/api/dashboard")
def dashboard():

    counts = {}

    for table in ALLOWED_TABLES:
        try:
            result = fetch_data(
                f"SELECT COUNT(*) AS total FROM `{table}`"
            )
            counts[table] = result[0]["total"]

        except Exception:
            counts[table] = None

    return jsonify(counts)


# Get all planets
def get_table_info(cursor, table_name):
    cursor.execute(f"SHOW COLUMNS FROM `{table_name}`")
    columns = cursor.fetchall()

    cursor.execute(
        f"SHOW KEYS FROM `{table_name}` WHERE Key_name = 'PRIMARY'"
    )
    primary_key = cursor.fetchone()

    if not primary_key:
        raise Exception("Primary key not found")

    return columns, primary_key["Column_name"]


# GET: View records
# POST: Add new records
@app.route("/api/tables/<table_name>", methods=["GET", "POST"])
def manage_table(table_name):

    if table_name not in ALLOWED_TABLES:
        return jsonify({"error": "Table not found"}), 404

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        columns, primary_key = get_table_info(cursor, table_name)

        if request.method == "GET":
            cursor.execute(f"SELECT * FROM `{table_name}`")
            records = cursor.fetchall()

            return jsonify(make_json_safe(records))

        if request.method == "POST":
            data = request.get_json(silent=True) or {}

            valid_columns = [
                col["Field"] for col in columns
                if "auto_increment" not in col["Extra"].lower()
                and "generated" not in col["Extra"].lower()
            ]

            data = {
                key: value for key, value in data.items()
                if key in valid_columns
            }

            if not data:
                return jsonify({"error": "No valid data provided"}), 400

            fields = list(data.keys())

            placeholders = ", ".join(["%s"] * len(fields))
            field_names = ", ".join(f"`{field}`" for field in fields)

            query = (
                f"INSERT INTO `{table_name}` "
                f"({field_names}) VALUES ({placeholders})"
            )

            cursor.execute(query, tuple(data.values()))
            connection.commit()

            return jsonify({
                "message": "Record added successfully",
                "id": cursor.lastrowid
            }), 201

    except Exception as error:
        if connection:
            connection.rollback()

        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# PUT: Edit a record
@app.route(
    "/api/tables/<table_name>/<int:record_id>",
    methods=["PUT", "DELETE"]
)
def update_or_delete(table_name, record_id):

    if table_name not in ALLOWED_TABLES:
        return jsonify({"error": "Table not found"}), 404

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        columns, primary_key = get_table_info(cursor, table_name)

        if request.method == "PUT":
            data = request.get_json(silent=True) or {}

            valid_columns = [
                col["Field"] for col in columns
                if col["Field"] != primary_key
                and "auto_increment" not in col["Extra"].lower()
                and "generated" not in col["Extra"].lower()
            ]

            data = {
                key: value for key, value in data.items()
                if key in valid_columns
            }

            if not data:
                return jsonify({"error": "No valid fields to update"}), 400

            updates = ", ".join(
                f"`{field}` = %s" for field in data
            )

            query = (
                f"UPDATE `{table_name}` SET {updates} "
                f"WHERE `{primary_key}` = %s"
            )

            cursor.execute(
                query,
                tuple(data.values()) + (record_id,)
            )

            if cursor.rowcount == 0:
                cursor.execute(
                    f"SELECT `{primary_key}` FROM `{table_name}` "
                    f"WHERE `{primary_key}` = %s",
                    (record_id,)
                )

                if not cursor.fetchone():
                    return jsonify({"error": "Record not found"}), 404

            connection.commit()

            return jsonify({
                "message": "Record updated successfully"
            })

        if request.method == "DELETE":
            cursor.execute(
                f"DELETE FROM `{table_name}` "
                f"WHERE `{primary_key}` = %s",
                (record_id,)
            )

            if cursor.rowcount == 0:
                return jsonify({"error": "Record not found"}), 404

            connection.commit()

            return jsonify({
                "message": "Record deleted successfully"
            })

    except Exception as error:
        if connection:
            connection.rollback()

        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Start application
if __name__ == "__main__":
    app.run(debug=True)