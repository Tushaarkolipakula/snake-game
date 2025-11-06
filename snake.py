import curses
import random

# Initialize the screen
screen = curses.initscr()
curses.curs_set(0)  # Hide cursor
height, width = screen.getmaxyx()
window = curses.newwin(height, width, 0, 0)
window.keypad(1)
window.timeout(100)  # Refresh every 100 ms

# Initial snake position and body
snake_x = width // 2
snake_y = height // 2
snake = [
    [snake_y, snake_x],
    [snake_y, snake_x - 1],
    [snake_y, snake_x - 2]
]

# Initial food position
food = [random.randint(1, height - 2), random.randint(1, width - 2)]
window.addch(food[0], food[1], curses.ACS_PI)

# Initial movement direction
key = curses.KEY_RIGHT

score = 0

while True:
    next_key = window.getch()
    key = key if next_key == -1 else next_key

    # Calculate new head position based on the key pressed
    head = snake[0][:]
    if key == curses.KEY_DOWN:
        head[0] += 1
    elif key == curses.KEY_UP:
        head[0] -= 1
    elif key == curses.KEY_LEFT:
        head[1] -= 1
    elif key == curses.KEY_RIGHT:
        head[1] += 1
    else:
        # Ignore other keys
        continue

    # Check if snake hits the border or itself
    if (head[0] in [0, height] or
        head[1] in [0, width] or
        head in snake):
        msg = f"Game Over! Score: {score}"
        window.addstr(height // 2, width // 2 - len(msg) // 2, msg)
        window.refresh()
        curses.napms(2000)
        curses.endwin()
        print(msg)
        break

    # Insert new head at the beginning of the snake list
    snake.insert(0, head)

    # Check if snake eats the food
    if head == food:
        score += 1
        food = None
        while food is None:
            nf = [random.randint(1, height - 2), random.randint(1, width - 2)]
            food = nf if nf not in snake else None
        window.addch(food[0], food[1], curses.ACS_PI)
    else:
        # Remove the tail segment
        tail = snake.pop()
        window.addch(tail[0], tail[1], ' ')

    # Draw the snake head
    window.addch(head[0], head[1], curses.ACS_CKBOARD)
