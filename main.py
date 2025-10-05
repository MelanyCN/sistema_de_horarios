from flask import Flask
from infrastructure.web.routes import routes

app = Flask(__name__)
app.register_blueprint(routes)

if __name__ == "__main__":
    print("Servidor iniciado en http://localhost:5000")
    app.run(debug=True)
