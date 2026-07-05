from flask import Flask, render_template
import pyodbc

app = Flask(__name__)

@app.route("/")
def home():
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=sqlserver;"
            "DATABASE=master;"
            "UID=sa;"
            "PWD=Password123!;"
            "TrustServerCertificate=yes;"
        )

        mensaje = "✅ Conexión exitosa a SQL Server"

        conn.close()

    except Exception as e:
        mensaje = f"❌ Error: {e}"

    return render_template("index.html", mensaje=mensaje)

app.run(host="0.0.0.0", port=5000)