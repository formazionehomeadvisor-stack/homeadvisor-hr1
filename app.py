
import os
from flask import Flask, render_template_string
from supabase import create_client

app = Flask(__name__)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = None

if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(
        SUPABASE_URL,
        SUPABASE_KEY
    )

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="it">
    <head>
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>Home Advisor HR</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f3f5f9;
                margin: 0;
                padding: 30px;
            }
            .header {
                background: #123b70;
                color: white;
                padding: 25px;
                border-radius: 12px;
            }
            .content {
                background: white;
                padding: 25px;
                margin-top: 20px;
                border-radius: 12px;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>HOME ADVISOR HR</h1>
            <p>Gestione Risorse Umane</p>
        </div>
        <div class="content">
            <h2>Benvenuto nel gestionale</h2>
            <p>Area aziendale in fase di configurazione.</p>
        </div>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run()
