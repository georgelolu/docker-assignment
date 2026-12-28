
import os
import time
import hashlib
from flask import Flask, request, render_template_string
import psycopg

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "lovedb")
DB_USER = os.getenv("DB_USER", "loveuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "lovepassword")
DB_PORT = os.getenv("DB_PORT", "5432")


def get_connection():
    return psycopg.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT,
        connect_timeout=5
    )


def initialize_database():
    for attempt in range(15):
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS calculations (
                            id SERIAL PRIMARY KEY,
                            name_one VARCHAR(100) NOT NULL,
                            name_two VARCHAR(100) NOT NULL,
                            percentage INTEGER NOT NULL,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    """)
            print("Database initialized successfully.")
            return
        except psycopg.OperationalError:
            print(f"Waiting for database... attempt {attempt + 1}/15")
            time.sleep(3)

    raise RuntimeError("Could not connect to PostgreSQL.")


def calculate_compatibility(name_one, name_two):
    names = sorted([name_one.lower().strip(), name_two.lower().strip()])
    combined = "|".join(names)

    digest = hashlib.sha256(combined.encode()).hexdigest()
    percentage = int(digest[:8], 16) % 101

    return percentage


def save_calculation(name_one, name_two, percentage):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO calculations
                (name_one, name_two, percentage)
                VALUES (%s, %s, %s)
                """,
                (name_one, name_two, percentage)
            )


def get_history():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT name_one, name_two, percentage, created_at
                FROM calculations
                ORDER BY id DESC
                LIMIT 10
            """)
            return cur.fetchall()


HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LoveSync | Compatibility Calculator</title>
    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #17142e, #51234d, #a23d65);
            color: white;
            padding: 35px 15px;
        }

        .container {
            max-width: 760px;
            margin: auto;
        }

        .hero {
            text-align: center;
            margin-bottom: 30px;
        }

        .heart {
            font-size: 55px;
        }

        h1 {
            font-size: 38px;
            margin: 10px 0;
        }

        .subtitle {
            color: #f4c9df;
            line-height: 1.6;
        }

        .panel {
            background: rgba(255,255,255,0.10);
            border: 1px solid rgba(255,255,255,0.2);
            backdrop-filter: blur(12px);
            border-radius: 18px;
            padding: 28px;
            margin-bottom: 24px;
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
        }

        label {
            display: block;
            margin: 15px 0 8px;
            font-weight: bold;
        }

        input {
            width: 100%;
            padding: 15px;
            border: none;
            border-radius: 9px;
            font-size: 16px;
            outline: none;
        }

        button {
            width: 100%;
            margin-top: 22px;
            padding: 15px;
            border: none;
            border-radius: 9px;
            background: #ff5c93;
            color: white;
            font-size: 17px;
            font-weight: bold;
            cursor: pointer;
            transition: 0.2s;
        }

        button:hover {
            background: #ff347e;
            transform: translateY(-2px);
        }

        .result {
            text-align: center;
            background: rgba(255,255,255,0.13);
            padding: 22px;
            margin-top: 20px;
            border-radius: 12px;
        }

        .score {
            font-size: 55px;
            font-weight: bold;
            color: #ff9cbd;
            margin: 12px;
        }

        .error {
            color: #ffd2d2;
            font-weight: bold;
            margin-top: 15px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
            font-size: 14px;
        }

        th, td {
            padding: 12px 7px;
            border-bottom: 1px solid rgba(255,255,255,0.2);
            text-align: left;
        }

        th {
            color: #ffb5d0;
        }

        footer {
            text-align: center;
            color: #e6c6d7;
            font-size: 13px;
            margin-top: 30px;
        }

        @media(max-width: 550px) {
            h1 { font-size: 29px; }
            .panel { padding: 18px; }
            table { font-size: 12px; }
        }
    </style>
</head>
<body>
<div class="container">

    <div class="hero">
        <div class="heart">💗</div>
        <h1>LoveSync Calculator</h1>
        <p class="subtitle">
            Discover your compatibility with someone special.
            Enter two names to calculate your love score.
        </p>
    </div>

    <div class="panel">
        <h2>💕 Check Your Compatibility</h2>

        <form method="POST">
            <label for="name_one">First Name</label>
            <input
                id="name_one"
                type="text"
                name="name_one"
                maxlength="100"
                placeholder="Enter first name"
                value="{{ name_one }}"
                required
            >

            <label for="name_two">Second Name</label>
            <input
                id="name_two"
                type="text"
                name="name_two"
                maxlength="100"
                placeholder="Enter second name"
                value="{{ name_two }}"
                required
            >

            <button type="submit">Calculate Compatibility ❤️</button>
        </form>

        {% if error %}
            <div class="error">{{ error }}</div>
        {% endif %}

        {% if result is not none %}
            <div class="result">
                <h3>{{ name_one }} + {{ name_two }}</h3>
                <div class="score">{{ result }}%</div>
                <p>{{ message }}</p>
                <small>Calculation successfully saved to PostgreSQL.</small>
            </div>
        {% endif %}
    </div>

    <div class="panel">
        <h2>📊 Recent Calculation History</h2>

        {% if history %}
        <table>
            <thead>
                <tr>
                    <th>First Name</th>
                    <th>Second Name</th>
                    <th>Score</th>
                </tr>
            </thead>
            <tbody>
                {% for item in history %}
                <tr>
                    <td>{{ item[0] }}</td>
                    <td>{{ item[1] }}</td>
                    <td>{{ item[2] }}%</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% else %}
            <p>No calculations yet. Try your first one!</p>
        {% endif %}
    </div>

    <footer>
        LoveSync | Built with Python, Flask, PostgreSQL and Docker
    </footer>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    message = ""
    error = ""
    name_one = ""
    name_two = ""

    if request.method == "POST":
        name_one = request.form.get("name_one", "").strip()
        name_two = request.form.get("name_two", "").strip()

        if not name_one or not name_two:
            error = "Please enter both names."
        elif len(name_one) > 100 or len(name_two) > 100:
            error = "Names must not exceed 100 characters."
        else:
            result = calculate_compatibility(name_one, name_two)

            if result >= 80:
                message = "An amazing connection! ❤️"
            elif result >= 60:
                message = "A promising connection! 💕"
            elif result >= 40:
                message = "There may be potential! 💗"
            else:
                message = "Every connection is unique! 🌸"

            save_calculation(name_one, name_two, result)

    history = get_history()

    return render_template_string(
        HTML,
        result=result,
        message=message,
        error=error,
        name_one=name_one,
        name_two=name_two,
        history=history
    )


@app.route("/health")
def health():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
        return {"status": "healthy", "database": "connected"}, 200
    except Exception:
        return {"status": "unhealthy", "database": "disconnected"}, 503


initialize_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

