from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

def init_db():
    db = sqlite3.connect('skola.db')
    db.execute("DROP TABLE IF EXISTS users")
    db.execute("DROP TABLE IF EXISTS config")
    # Veřejná tabulka
    db.execute("CREATE TABLE users (id INTEGER, name TEXT, role TEXT)")
    db.execute("INSERT INTO users VALUES (1, 'Administrator', 'Boss')")
    db.execute("INSERT INTO users VALUES (2, 'Jan Novák', 'Student')")
    db.execute("INSERT INTO users VALUES (3, 'Petr Svoboda', 'Učitel')")
    # Skrytá tabulka s vlajkou
    db.execute("CREATE TABLE config (key TEXT, value TEXT)")
    db.execute("INSERT INTO config VALUES ('admin_email', 'admin@skola.cz')")
    db.execute("INSERT INTO config VALUES ('flag', 'FLAG{Sql_Un1on_M4st3r_S0SE}')")
    db.commit()

HTML_TEMPLATE = """
<h2>Vyhledávání v seznamu uživatelů</h2>
<form method="GET">
    Jméno uživatele: <input type="text" name="search">
    <input type="submit" value="Hledat">
</form>
<hr>
{% if results %}
    <ul>
    {% for row in results %}
        <li>Uživatel: {{ row[0] }} | Pozice: {{ row[1] }}</li>
    {% endfor %}
    </ul>
{% elif msg %}
    <p>{{ msg }}</p>
{% endif %}
"""

@app.route('/')
def index():
    search = request.args.get('search', '')
    results = []
    msg = ""
    if search:
        db = sqlite3.connect('skola.db')
        # ZRANITELNOST: SQL Injection přes f-string
        query = f"SELECT name, role FROM users WHERE name LIKE '%{search}%'"
        try:
            cursor = db.execute(query)
            results = cursor.fetchall()
            if not results:
                msg = "Nikdo nebyl nalezen."
        except Exception as e:
            msg = f"SQL Chyba: {e}"
    return render_template_string(HTML_TEMPLATE, results=results, msg=msg)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=False)
