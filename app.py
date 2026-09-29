from flask import Flask, render_template, jsonify, request
from game import SnakeGame
from laya_agent import LayaAgent

app = Flask(__name__)

game = SnakeGame()
agent = LayaAgent()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/state")
def state():
    return jsonify(game.get_state())


@app.route("/move", methods=["POST"])
def move():
    data = request.get_json()

    direction = data.get("direction")

    if direction:
        game.change_direction(direction)

    game.step()

    return jsonify(game.get_state())


@app.route("/ai-move", methods=["POST"])
def ai_move():

    if not game.alive:
        return jsonify(game.get_state())

    state = game.get_state()

    direction = agent.choose_move(state)

    game.change_direction(direction)

    game.step()

    return jsonify(game.get_state())


@app.route("/reset", methods=["POST"])
def reset():

    global game

    game = SnakeGame()

    return jsonify(game.get_state())


if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )