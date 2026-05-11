import os
import subprocess
import sys

# 自動安裝 Flask (避開 antigravity 彩蛋衝突)
try:
    from flask import Flask
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
    from flask import Flask

app = Flask(__name__)

# --- 配色設定 ---
THEME_COLOR = "#2c3e50"
ACCENT_COLOR = "#3498db"

@app.route('/')
def resume():
    return f"""
    <html>
        <head>
            <meta charset="utf-8">
            <style>
                body {{ font-family: sans-serif; background-color: {THEME_COLOR}; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }}
                .card {{ background: white; padding: 40px; border-radius: 20px; box-shadow: 0 15px 30px rgba(0,0,0,0.3); text-align: center; }}
                .btn {{ background-color: {ACCENT_COLOR}; color: white; border: none; padding: 12px 25px; border-radius: 8px; cursor: pointer; text-decoration: none; display: inline-block; }}
            </style>
        </head>
        <body>
            <div class="card">
                <h1 style="color:{THEME_COLOR}">我的互動履歷</h1>
                <p>你好！這是我的個人網站。</p>
                <button class="btn" onclick="alert('聯絡我：example@mail.com')">聯絡資訊</button>
            </div>
        </body>
    </html>
    """

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)