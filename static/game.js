const board = document.getElementById("game-board");

const scoreElement = document.getElementById("score");

const statusElement = document.getElementById("status");

let aiRunning = false;

let aiTimer = null;


function drawGame(state) {

    board.innerHTML = "";

    const totalCells = state.width * state.height;

    for (let i = 0; i < totalCells; i++) {

        const cell = document.createElement("div");

        cell.classList.add("cell");

        const x = i % state.width;

        const y = Math.floor(i / state.width);

        // Snake

        const snakeIndex = state.snake.findIndex(
            part => part[0] === x && part[1] === y
        );

        if (snakeIndex !== -1) {

            cell.classList.add("snake");

            if (snakeIndex === 0) {
                cell.classList.add("head");
            }
        }

        // Food

        if (
            state.food[0] === x &&
            state.food[1] === y
        ) {

            cell.classList.add("food");
        }

        board.appendChild(cell);
    }

    scoreElement.textContent = state.score;

    if (!state.alive) {

        statusElement.textContent =
            "💀 Game Over!";
    }
}


async function getState() {

    const response = await fetch("/state");

    const state = await response.json();

    drawGame(state);
}


async function manualMove(direction) {

    if (aiRunning) {
        return;
    }

    const response = await fetch(
        "/move",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                direction: direction
            })
        }
    );

    const state = await response.json();

    drawGame(state);
}


async function aiMove() {

    if (!aiRunning) {
        return;
    }

    const response = await fetch(
        "/ai-move",
        {
            method: "POST"
        }
    );

    const state = await response.json();

    drawGame(state);

    if (!state.alive) {

        aiRunning = false;

        clearInterval(aiTimer);

        statusElement.textContent =
            "💀 AI Game Over!";
    }
}


function startAI() {

    if (aiRunning) {
        return;
    }

    aiRunning = true;

    statusElement.textContent =
        "🤖 AI is playing...";

    aiTimer = setInterval(
        aiMove,
        150
    );
}


async function resetGame() {

    aiRunning = false;

    clearInterval(aiTimer);

    const response = await fetch(
        "/reset",
        {
            method: "POST"
        }
    );

    const state = await response.json();

    drawGame(state);

    statusElement.textContent =
        'Press "Start AI" to let the AI play.';
}


// Keyboard controls

document.addEventListener(
    "keydown",
    function(event) {

        const keys = {
            ArrowUp: "UP",
            ArrowDown: "DOWN",
            ArrowLeft: "LEFT",
            ArrowRight: "RIGHT"
        };

        if (keys[event.key]) {

            event.preventDefault();

            manualMove(keys[event.key]);
        }
    }
);


// Initial game

getState();