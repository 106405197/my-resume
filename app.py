from antigravity import WebApp

app = WebApp(__name__)

# 這裡可以修改你的配色
THEME_COLOR = "#2c3e50"  # 深藍色背景
ACCENT_COLOR = "#3498db" # 按鈕藍色

@app.route('/')
def resume():
    return f"""
    <html>
        <head>
            <style>
                body {{ font-family: sans-serif; background-color: {THEME_COLOR}; color: white; text-align: center; padding: 50px; }}
                .card {{ background: white; color: #333; padding: 30px; border-radius: 15px; display: inline-block; box-shadow: 0 10px 20px rgba(0,0,0,0.5); }}
                .btn {{ background-color: {ACCENT_COLOR}; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; text-decoration: none; font-weight: bold; }}
                .btn:hover {{ opacity: 0.8; }}
            </style>
        </head>
        <body>
            <div class card>
                <h1 style="color:{THEME_COLOR}">我的互動履歷</h1>
                <p>這裡是我的自我介紹與工作經歷...</p>
                <hr>
                <p>想了解更多嗎？</p>
                <button class="btn" onclick="alert('聯絡我：example@mail.com')">聯絡資訊</button>
                <a href="https://github.com" class="btn" style="margin-left:10px">查看我的專案</a>
            </div>
        </body>
    </html>
    """

if __name__ == '__main__':
    # 這裡記得要改，Render 才會動
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)