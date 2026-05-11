import os
import subprocess
import sys

# --- 1. 自動安裝零件 (這段不要動，保證 Render 能跑) ---
try:
    import antigravity
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "antigravity"])
    import antigravity

from antigravity import WebApp

app = WebApp(__name__)

# --- 2. 這裡設定你想要的配色 (可以自己改顏色代碼) ---
THEME_COLOR = "#2c3e50"   # 深藍背景色
CARD_COLOR = "#ffffff"    # 白色字卡背景
ACCENT_COLOR = "#3498db"  # 按鈕藍色

# --- 3. 網頁內容設定 ---
@app.route('/')
def resume():
    return f"""
    <html>
        <head>
            <meta charset="utf-8">
            <title>我的互動履歷</title>
            <style>
                body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: {THEME_COLOR}; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }}
                .card {{ background: {CARD_COLOR}; padding: 40px; border-radius: 20px; box-shadow: 0 15px 30px rgba(0,0,0,0.3); text-align: center; max-width: 400px; }}
                h1 {{ color: {THEME_COLOR}; margin-bottom: 10px; }}
                p {{ color: #555; line-height: 1.6; }}
                .btn {{ background-color: {ACCENT_COLOR}; color: white; border: none; padding: 12px 25px; border-radius: 8px; cursor: pointer; font-size: 16px; font-weight: bold; text-decoration: none; display: inline-block; transition: 0.3s; }}
                .btn:hover {{ opacity: 0.8; transform: translateY(-2px); }}
            </style>
        </head>
        <body>
            <div class="card">
                <h1>我的互動履歷</h1>
                <p>你好！這是我利用 <b>Antigravity</b> 製作的網站。<br>目前我正在學習 Git 與雲端部署。</p>
                <hr style="border: 0; border-top: 1px solid #eee; margin: 20px 0;">
                
                <button class="btn" onclick="alert('聯絡信箱：example@mail.com')">聯絡我</button>
                
                <a href="https://github.com" class="btn" style="margin-top: 10px;">查看我的作品集</a>
            </div>
        </body>
    </html>
    """

# --- 4. 啟動伺服器 ---
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)