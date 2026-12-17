
from flask import Flask, request, jsonify

app = Flask(__name__)

historique = []

@app.route("/")
def accueil():
    return "Calculatrice DevOps fonctionne !"

@app.route("/calcul", methods=["GET"])
def calcul():
    try:
        a = float(request.args.get("a"))
        b = float(request.args.get("b"))
        op = request.args.get("op")

        if op == "addition":
            resultat = a + b

        elif op == "soustraction":
            resultat = a - b

        elif op == "multiplication":
            resultat = a * b

        elif op == "division":
            if b == 0:
                return jsonify({"erreur": "Division par zéro"}), 400
            resultat = a / b

        else:
            return jsonify({"erreur": "Opération inconnue"}), 400

        historique.append({
            "a": a,
            "b": b,
            "operation": op,
            "resultat": resultat
        })

        return jsonify({"resultat": resultat})

    except (TypeError, ValueError):
        return jsonify({"erreur": "Paramètres invalides"}), 400


@app.route("/historique")
def afficher_historique():
    return jsonify(historique)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

