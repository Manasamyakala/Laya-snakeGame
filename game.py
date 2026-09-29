import random


class SnakeGame:

    def __init__(self):

        self.width = 20
        self.height = 20

        self.reset()

    def reset(self):

        self.snake = [
            [10, 10],
            [9, 10],
            [8, 10]
        ]

        self.direction = "RIGHT"

        self.food = self.generate_food()

        self.score = 0

        self.alive = True

    def generate_food(self):

        while True:

            food = [
                random.randint(0, self.width - 1),
                random.randint(0, self.height - 1)
            ]

            if food not in self.snake:
                return food

    def change_direction(self, new_direction):

        opposite = {
            "UP": "DOWN",
            "DOWN": "UP",
            "LEFT": "RIGHT",
            "RIGHT": "LEFT"
        }

        if new_direction not in opposite:
            return

        if new_direction == opposite[self.direction]:
            return

        self.direction = new_direction

    def step(self):

        if not self.alive:
            return

        head_x, head_y = self.snake[0]

        if self.direction == "UP":
            new_head = [head_x, head_y - 1]

        elif self.direction == "DOWN":
            new_head = [head_x, head_y + 1]

        elif self.direction == "LEFT":
            new_head = [head_x - 1, head_y]

        else:
            new_head = [head_x + 1, head_y]

        # Wall collision
        if (
            new_head[0] < 0
            or new_head[0] >= self.width
            or new_head[1] < 0
            or new_head[1] >= self.height
        ):
            self.alive = False
            return

        # Body collision
        if new_head in self.snake:
            self.alive = False
            return

        self.snake.insert(0, new_head)

        # Food collision
        if new_head == self.food:

            self.score += 1

            self.food = self.generate_food()

        else:

            self.snake.pop()

    def get_state(self):

        return {
            "width": self.width,
            "height": self.height,

            "snake": self.snake,

            "food": self.food,

            "direction": self.direction,

            "score": self.score,

            "alive": self.alive
        }