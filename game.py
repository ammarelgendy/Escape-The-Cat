import pygame
from algorithms import a_star, greedy, hill_climbing

# ---------- SETTINGS ----------
TILE = 40
MAZE = [
    "###############",
    "#.....#.......#",
    "#.###.#.#####.#",
    "#.#.......#...#",
    "#.#.#####.#.###",
    "#...#...#.#...#",
    "###.#.#.#.###.#",
    "#...#.#...#...#",
    "#.###.#####.#.#",
    "#.....#.....#.#",
    "#.###.#.###.#.#",
    "#.#...#...#.#.#",
    "#.#.#####.#.#.#",
    "#.............#",
    "###############",
]
ROWS = len(MAZE)
COLS = len(MAZE[0])

WALL_COLOR   = (40, 60, 120)
FLOOR_COLOR  = (230, 230, 230)
MOUSE_COLOR  = (150, 150, 150)
CAT_COLOR    = (230, 120, 30)
CHEESE_COLOR = (250, 210, 50)
PATH_COLOR   = (255, 170, 90)     # light orange dots for the cat's plan
BAR_COLOR    = (20, 20, 30)       # dark info bar at the bottom
BAR_HEIGHT   = 70                 # height of the info bar in pixels

CAT_SPEED = 20                    # cat moves once every 20 frames (bigger = slower)

MOUSE_START = (1, 1)
CAT_START   = (13, 13)
CHEESE_START = [(1, 13), (5, 6), (7, 13), (9, 1), (13, 7)]

CAT_NAMES = {1: "Smart Cat (A*)", 2: "Greedy Cat (Greedy)", 3: "Stuck Cat (Hill Climbing)"}


# ---------- HELPERS ----------
def is_wall(row, col):
    return MAZE[row][col] == "#"


def new_game():                   # puts everything back at the start
    mouse_pos = MOUSE_START
    cat_pos = CAT_START
    cheese = list(CHEESE_START)   # a fresh copy of the cheese list
    state = "playing"             # can be "playing", "won" or "lost"
    stats = {                     # numbers for the report
        "last": 0,                # nodes expanded in the latest search
        "total": 0,               # nodes expanded in the whole game
        "steps": 0,               # how many steps the cat took
        "stuck": 0,               # how many times the cat could not move
    }
    return mouse_pos, cat_pos, cheese, state, stats


def print_report(result, cat_mode, stats, eaten):   # summary in the terminal
    print("----------------------------------------")
    print("Result:        ", result)
    print("Cat:           ", CAT_NAMES[cat_mode])
    print("Cheese eaten:  ", eaten, "/", len(CHEESE_START))
    print("Cat steps:     ", stats["steps"])
    print("Nodes expanded:", stats["total"])
    print("Times stuck:   ", stats["stuck"])


# ---------- DRAWING ----------
def draw_maze(screen):
    for row in range(ROWS):
        for col in range(COLS):
            x = col * TILE
            y = row * TILE
            if MAZE[row][col] == "#":
                color = WALL_COLOR
            else:
                color = FLOOR_COLOR
            pygame.draw.rect(screen, color, (x, y, TILE, TILE))


def draw_mouse(screen, pos):
    """Original cartoon mouse: small grey body, big pink ears, long tail."""
    row, col = pos
    x = col * TILE
    y = row * TILE
    cx = x + TILE // 2
    cy = y + TILE // 2 + 3

    grey = (175, 175, 185)
    dark = (120, 120, 130)
    pink = (245, 160, 180)
    black = (20, 20, 20)

    # tail (curvy line behind the body)
    pygame.draw.lines(screen, pink, False,
                      [(cx + 8, cy + 8), (cx + 14, cy + 12), (cx + 17, cy + 7), (cx + 19, cy + 13)], 2)
    # ears
    pygame.draw.circle(screen, grey, (cx - 9, cy - 9), 7)
    pygame.draw.circle(screen, grey, (cx + 9, cy - 9), 7)
    pygame.draw.circle(screen, pink, (cx - 9, cy - 9), 4)
    pygame.draw.circle(screen, pink, (cx + 9, cy - 9), 4)
    # head / body
    pygame.draw.ellipse(screen, grey, (cx - 10, cy - 9, 20, 18))
    pygame.draw.ellipse(screen, dark, (cx - 10, cy - 9, 20, 18), 1)
    # eyes
    pygame.draw.circle(screen, black, (cx - 4, cy - 2), 2)
    pygame.draw.circle(screen, black, (cx + 4, cy - 2), 2)
    # nose
    pygame.draw.circle(screen, pink, (cx, cy + 3), 2)
    # whiskers
    pygame.draw.line(screen, dark, (cx - 2, cy + 3), (cx - 9, cy + 1), 1)
    pygame.draw.line(screen, dark, (cx - 2, cy + 4), (cx - 9, cy + 6), 1)
    pygame.draw.line(screen, dark, (cx + 2, cy + 3), (cx + 9, cy + 1), 1)
    pygame.draw.line(screen, dark, (cx + 2, cy + 4), (cx + 9, cy + 6), 1)


def draw_cat(screen, pos):
    """Original cartoon cat: ginger tabby with stripes and green eyes."""
    row, col = pos
    x = col * TILE
    y = row * TILE
    cx = x + TILE // 2
    cy = y + TILE // 2 + 3

    orange = (235, 135, 40)
    stripe = (180, 85, 20)
    pink = (245, 160, 180)
    green = (90, 200, 90)
    black = (20, 20, 20)
    white = (255, 245, 230)

    # ears (outer orange, inner pink)
    pygame.draw.polygon(screen, orange, [(cx - 15, cy - 4), (cx - 12, cy - 19), (cx - 3, cy - 11)])
    pygame.draw.polygon(screen, orange, [(cx + 15, cy - 4), (cx + 12, cy - 19), (cx + 3, cy - 11)])
    pygame.draw.polygon(screen, pink, [(cx - 12, cy - 7), (cx - 11, cy - 15), (cx - 6, cy - 10)])
    pygame.draw.polygon(screen, pink, [(cx + 12, cy - 7), (cx + 11, cy - 15), (cx + 6, cy - 10)])
    # head
    pygame.draw.circle(screen, orange, (cx, cy), 14)
    # forehead stripes
    pygame.draw.line(screen, stripe, (cx, cy - 13), (cx, cy - 7), 2)
    pygame.draw.line(screen, stripe, (cx - 5, cy - 12), (cx - 4, cy - 7), 2)
    pygame.draw.line(screen, stripe, (cx + 5, cy - 12), (cx + 4, cy - 7), 2)
    # muzzle
    pygame.draw.ellipse(screen, white, (cx - 7, cy + 1, 14, 10))
    # eyes: green with slit pupils
    pygame.draw.ellipse(screen, green, (cx - 9, cy - 5, 7, 7))
    pygame.draw.ellipse(screen, green, (cx + 2, cy - 5, 7, 7))
    pygame.draw.line(screen, black, (cx - 6, cy - 4), (cx - 6, cy + 1), 2)
    pygame.draw.line(screen, black, (cx + 5, cy - 4), (cx + 5, cy + 1), 2)
    # nose
    pygame.draw.polygon(screen, pink, [(cx - 2, cy + 2), (cx + 2, cy + 2), (cx, cy + 4)])
    # whiskers
    for dy in (4, 7):
        pygame.draw.line(screen, black, (cx - 5, cy + dy), (cx - 17, cy + dy - 2), 1)
        pygame.draw.line(screen, black, (cx + 5, cy + dy), (cx + 17, cy + dy - 2), 1)


def draw_cheese(screen, cheese):
    for row, col in cheese:
        x = col * TILE
        y = row * TILE
        pygame.draw.polygon(screen, CHEESE_COLOR, [(x + 8, y + 30), (x + 32, y + 30), (x + 32, y + 12)])


def draw_path(screen, path):      # dots showing where the cat plans to go
    for row, col in path[1:-1]:   # skip the cat's own square and the mouse's square
        center_x = col * TILE + TILE // 2
        center_y = row * TILE + TILE // 2
        pygame.draw.circle(screen, PATH_COLOR, (center_x, center_y), 5)


def draw_info_bar(screen, cat_mode, stats, eaten):   # live numbers under the maze
    top = ROWS * TILE
    pygame.draw.rect(screen, BAR_COLOR, (0, top, COLS * TILE, BAR_HEIGHT))
    font = pygame.font.SysFont(None, 24)
    line1 = CAT_NAMES[cat_mode] + "    Cheese: " + str(eaten) + "/" + str(len(CHEESE_START))
    line2 = ("Last search: " + str(stats["last"]) + " nodes    Total: " + str(stats["total"])
             + "    Steps: " + str(stats["steps"]) + "    Stuck: " + str(stats["stuck"]))
    screen.blit(font.render(line1, True, (255, 255, 255)), (10, top + 12))
    screen.blit(font.render(line2, True, (180, 220, 255)), (10, top + 38))


def draw_message(screen, title, subtitle, color):
    overlay = pygame.Surface((COLS * TILE, ROWS * TILE))
    overlay.set_alpha(180)        # see-through dark layer
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    big_font = pygame.font.SysFont(None, 72)
    small_font = pygame.font.SysFont(None, 32)
    title_img = big_font.render(title, True, color)
    sub_img = small_font.render(subtitle, True, (255, 255, 255))
    center_x = COLS * TILE // 2
    center_y = ROWS * TILE // 2
    screen.blit(title_img, title_img.get_rect(center=(center_x, center_y - 25)))
    screen.blit(sub_img, sub_img.get_rect(center=(center_x, center_y + 30)))


# ---------- GAME ----------
# Stop Windows from blowing the window up with display scaling (it made the window
# taller than the screen and cut off the info bar). SCALED below resizes it properly.
try:
    import ctypes
    ctypes.windll.user32.SetProcessDPIAware()
except (ImportError, AttributeError, OSError):
    pass                          # not on Windows: nothing to do

pygame.init()
# SCALED: the game is drawn at its normal size, then stretched evenly to fit the window.
# RESIZABLE: the window can be resized and maximized.
screen = pygame.display.set_mode((COLS * TILE, ROWS * TILE + BAR_HEIGHT),
                                 pygame.SCALED | pygame.RESIZABLE)
pygame.display.set_caption("Escape the Cat")
clock = pygame.time.Clock()

mouse_pos, cat_pos, cheese, state, stats = new_game()
frame_count = 0
cat_path = []                     # the cat's latest plan
show_path = True                  # press P to show / hide it
cat_mode = 1                      # 1 = A*, 2 = Greedy, 3 = Hill Climbing

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # keys that work any time
            if event.key == pygame.K_1:
                cat_mode = 1
            elif event.key == pygame.K_2:
                cat_mode = 2
            elif event.key == pygame.K_3:
                cat_mode = 3
            elif event.key == pygame.K_r:                    # R = restart
                mouse_pos, cat_pos, cheese, state, stats = new_game()
                cat_path = []
            elif event.key == pygame.K_p:                    # P = show / hide path
                show_path = not show_path

            # arrow keys only work while playing
            if state == "playing":
                row, col = mouse_pos
                if event.key == pygame.K_UP:
                    row -= 1
                elif event.key == pygame.K_DOWN:
                    row += 1
                elif event.key == pygame.K_LEFT:
                    col -= 1
                elif event.key == pygame.K_RIGHT:
                    col += 1

                if not is_wall(row, col):
                    mouse_pos = (row, col)

                # eat cheese
                if mouse_pos in cheese:
                    cheese.remove(mouse_pos)
                    if len(cheese) == 0:
                        state = "won"
                        print_report("WON", cat_mode, stats, len(CHEESE_START))

    # ---- CAT AI (only while playing) ----
    if state == "playing":
        frame_count += 1
        if frame_count >= CAT_SPEED:
            frame_count = 0
            if cat_mode == 1:
                path, expanded = a_star(MAZE, cat_pos, mouse_pos)
            elif cat_mode == 2:
                path, expanded = greedy(MAZE, cat_pos, mouse_pos)
            else:
                path, expanded = hill_climbing(MAZE, cat_pos, mouse_pos)

            # update the numbers
            stats["last"] = expanded
            stats["total"] += expanded
            cat_path = path

            if len(path) > 1:
                cat_pos = path[1]
                stats["steps"] += 1
            else:
                stats["stuck"] += 1   # no move = stuck (happens with Hill Climbing)

        # ---- CAUGHT? ----
        if cat_pos == mouse_pos:
            state = "lost"
            print_report("CAUGHT", cat_mode, stats, len(CHEESE_START) - len(cheese))

    # ---- DRAW EVERYTHING ----
    eaten = len(CHEESE_START) - len(cheese)
    draw_maze(screen)
    if show_path:
        draw_path(screen, cat_path)
    draw_cheese(screen, cheese)
    draw_mouse(screen, mouse_pos)
    draw_cat(screen, cat_pos)
    draw_info_bar(screen, cat_mode, stats, eaten)

    if state == "won":
        draw_message(screen, "YOU WIN!", "Press R to play again", (100, 230, 100))
    elif state == "lost":
        draw_message(screen, "CAUGHT!", "Press R to try again", (240, 80, 80))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()