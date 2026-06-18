from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Bienvenido a mi proyecto Flask desplegado en Render"

if __name__ == "__main__":
    app.run()
