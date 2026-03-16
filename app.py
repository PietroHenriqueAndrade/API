from flask import Flask, jsonify
from mensagem import Mensagem

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False  

@app.route("/")
def home():
    return jsonify({
        "mensagem": "API de Mensagens funcionando"
    })

@app.route("/api/mensagem", methods=["GET"])
def obter_mensagem():

    mensagem = Mensagem(
        texto="Olá! Esta mensagem veio da API.",
        autor="Pietro"
    )

    return jsonify(mensagem.to_json())


if __name__ == "__main__":
    app.run(debug=True)