from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <html>
        <head>
            <title>Hola Mundo - Vanessa Collado</title>
        </head>
        <body style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1>¡Hola Mundo! 🇩🇴</h1>
            <h2>Les manda un saludo Vanessa Collado desde RD</h2>
            <p>Mi primera aplicación web con Docker.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
