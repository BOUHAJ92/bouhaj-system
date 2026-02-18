from flask import Flask, render_template_string, request

app = Flask(__name__)

# واجهة النظام الاحترافية
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>BOUHAJ SYSTEM v2.0</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #050508; color: #00d4ff; font-family: sans-serif; }
        .hero-card { background: rgba(20, 20, 35, 0.7); border: 1px solid #00d4ff; border-radius: 15px; padding: 40px; margin-top: 50px; box-shadow: 0 0 20px #00d4ff33; }
        .nav-link { color: #00d4ff !important; font-weight: bold; }
        .section-btn { border: 1px solid #00d4ff; padding: 15px; border-radius: 10px; display: block; text-decoration: none; color: white; transition: 0.3s; margin-bottom: 10px; }
        .section-btn:hover { background: #00d4ff; color: #000; box-shadow: 0 0 30px #00d4ff; }
    </style>
</head>
<body>
    <nav class="navbar navbar-dark bg-dark border-bottom border-info">
        <div class="container">
            <a class="navbar-brand" href="/">🛡️ BOUHAJ SYSTEM</a>
            <div class="d-flex">
                <a class="nav-link" href="/login">تسجيل الدخول</a>
            </div>
        </div>
    </nav>
    <div class="container text-center">
        <div class="hero-card">
            <h1 class="mb-4">نظام إدارة البيانات المتقدم</h1>
            <p class="text-secondary">أرشفة وثائق | حلول تقنية | منصات CPA</p>
            <hr class="bg-info">
            <div class="row g-3">
                <div class="col-md-4"><a href="/docs" class="section-btn">📁 الوثائق الرسمية</a></div>
                <div class="col-md-4"><a href="/solutions" class="section-btn">⚙️ الحلول البرمجية</a></div>
                <div class="col-md-4"><a href="/cpa-hub" class="section-btn">🔗 مركز CPA</a></div>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/docs')
def docs():
    return "<body style='background:#000; color:#00d4ff; padding:50px;'><h2>🔐 مخزن الوثائق</h2><a href='/'>رجوع</a></body>"

@app.route('/login')
def login():
    return "<body style='background:#050508; color:#00d4ff; text-align:center; padding-top:100px;'><h3>بوابة الدخول</h3><form><input type='text' placeholder='ID'><br><br><input type='password' placeholder='Key'><br><br><button>دخول</button></form></body>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
