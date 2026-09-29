class LayaAgent:

    def __init__(self):

        print("AI Agent initialized")

    def choose_move(self, state):

        snake = state["snake"]

        head = snake[0]

        food = state["food"]

        current_direction = state["direction"]

        possible_moves = [
            "UP",
            "DOWN",
            "LEFT",
            "RIGHT"
        ]

        safe_moves = []

        for move in possible_moves:

            if self.is_safe(
                move,
                state
            ):
                safe_moves.append(move)

        if not safe_moves:
            return current_direction

        # Prefer a move that gets closer to food

        best_move = safe_moves[0]

        best_distance = float("inf")

        for move in safe_moves:

            x, y = head

            if move == "UP":
                y -= 1

            elif move == "DOWN":
                y += 1

            elif move == "LEFT":
                x -= 1

            elif move == "RIGHT":
                x += 1

            distance = (
                abs(x - food[0])
                + abs(y - food[1])
            )

            if distance < best_distance:

                best_distance = distance

                best_move = move

        return best_move

    def is_safe(self, move, state):

        snake = state["snake"]

        head_x, head_y = snake[0]

        width = state["width"]
        height = state["height"]

        x = head_x
        y = head_y

        if move == "UP":
            y -= 1

        elif move == "DOWN":
            y += 1

        elif move == "LEFT":
            x -= 1

        elif move == "RIGHT":
            x += 1

        # Wall

        if x < 0 or x >= width:
            return False

        if y < 0 or y >= height:
            return False

        # Body

        if [x, y] in snake:
            return False

        # Don't immediately reverse

        opposite = {
            "UP": "DOWN",
            "DOWN": "UP",
            "LEFT": "RIGHT",
            "RIGHT": "LEFT"
        }

        if move == opposite[state["direction"]]:
            return False

        return True