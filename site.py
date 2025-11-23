from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang='pt-BR'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>PXY TEAM - RGB</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', sans-serif;
            color: white;
            text-align: center;
            background: linear-gradient(270deg, #ff0000, #00ff00, #0000ff);
            background-size: 600% 600%;
            animation: rgbBG 7s ease infinite;
        }
        @keyframes rgbBG {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        header {
            padding: 40px;
            background: rgba(0, 0, 0, 0.4);
            border-bottom: 2px solid white;
            backdrop-filter: blur(4px);
        }
        .title {
            font-size: 60px;
            margin: 0;
            font-weight: bold;
            animation: rgbText 2s infinite;
        }
        @keyframes rgbText {
            0% { text-shadow: 0 0 15px red; }
            33% { text-shadow: 0 0 15px lime; }
            66% { text-shadow: 0 0 15px blue; }
            100% { text-shadow: 0 0 15px red; }
        }
        .card {
            margin: 40px auto;
            padding: 25px;
            width: 80%;
            max-width: 600px;
            background: rgba(0, 0, 0, 0.65);
            border-radius: 15px;
            box-shadow: 0 0 25px rgba(255,255,255,0.4);
        }
        a {
            color: cyan;
            font-size: 22px;
            font-weight: bold;
            text-decoration: none;
            transition: 0.3s;
        }
        a:hover {
            color: yellow;
            text-shadow: 0 0 12px yellow;
        }
        footer {
            margin-top: 40px;
            padding: 20px;
            background: rgba(0,0,0,0.45);
        }
    </style>
</head>
<body>
    <header>
        <h1 class='title'>PXY TEAM</h1>
        <h3>Dono: <strong>azaelx64</strong></h3>
    </header>

    <iframe width="0" height="0" 
        src="https://www.youtube.com/embed/1LfVeg0FxpY?autoplay=1&loop=1&playlist=1LfVeg0FxpY" 
        frameborder="0" allow="autoplay">
    </iframe>

    <div class='card'>
        <h2>🌐 Nosso Discord</h2>
        <a href='https://discord.gg/Dg9bC8KfvW' target='_blank'>Entrar no Discord</a>
    </div>

    <div class='card'>
        <h2>📸 Meu Instagram</h2>
        <a href='https://www.instagram.com/azaelx64._' target='_blank'>Instagram do Dono</a>
    </div>

    <div class='card'>
        <h2>⚡ Sobre o Grupo</h2>
        <p>A PXY é focada em proteger comunidades e manter a ordem. Somos unidos, fortes e sempre ativos.</p>
    </div>

    <footer>
        © 2025 PXY TEAM — Feito em Python + Flask
    </footer>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
