from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    error = None
    if request.method == 'POST':
        search = request.form['search']
        conn = get_db_connection()
        try:
            query = f"SELECT username, password FROM users WHERE username = '{search}'"
            print("[DEBUG] Executing:", query)
            results = conn.execute(query).fetchall()
        except Exception as e:
            error = str(e)
        finally:
            conn.close()
    return render_template('index.html', results=results, error=error)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
