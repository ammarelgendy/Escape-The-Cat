import pygame
from algorithms import a_star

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

WALL_COLOR  = (40, 60, 120)
FLOOR_COLOR = (230, 230, 230)
MOUSE_COLOR = (150, 150, 150)   # NEW: grey mouse
CAT_COLOR   = (230, 120, 30)    # orange cat
CAT_SPEED = 20                  # cat moves once every 20 frames (bigger = slower)

# ---------- HELPERS ----------
def is_wall(row, col):           # NEW: True if this square is a wall
    return MAZE[row][col] == "#"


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


def draw_mouse(screen, pos):     # NEW: draw the mouse as a circle
    row, col = pos
    center_x = col * TILE + TILE // 2
    center_y = row * TILE + TILE // 2
    pygame.draw.circle(screen, MOUSE_COLOR, (center_x, center_y), TILE // 2 - 6)

def draw_cat(screen, pos):
    row, col = pos
    x = col * TILE
    y = row * TILE
    cx = x + TILE // 2
    cy = y + TILE // 2
    # two triangle ears
    pygame.draw.polygon(screen, CAT_COLOR, [(x + 6, y + 14), (x + 12, y + 2), (x + 18, y + 12)])
    pygame.draw.polygon(screen, CAT_COLOR, [(x + 22, y + 12), (x + 28, y + 2), (x + 34, y + 14)])
    # round head
    pygame.draw.circle(screen, CAT_COLOR, (cx, cy + 3), TILE // 2 - 6)
# ---------- GAME ----------
pygame.init()
screen = pygame.display.set_mode((COLS * TILE, ROWS * TILE))
pygame.display.set_caption("Escape the Cat")
clock = pygame.time.Clock()

mouse_pos = (1, 1)               # NEW: start at top-left corner (row 1, col 1)
cat_pos = (13, 13)               # cat starts at the bottom-right corner
frame_count = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # NEW: arrow keys move the mouse one square
        if event.type == pygame.KEYDOWN:
            row, col = mouse_pos
            if event.key == pygame.K_UP:
                row -= 1
            elif event.key == pygame.K_DOWN:
                row += 1
            elif event.key == pygame.K_LEFT:
                col -= 1
            elif event.key == pygame.K_RIGHT:
                col += 1

            if not is_wall(row, col):        # only move if it's not a wall
                mouse_pos = (row, col)

    # ---- CAT AI ----
    frame_count += 1
    if frame_count >= CAT_SPEED:
        frame_count = 0
        path, expanded = a_star(MAZE, cat_pos, mouse_pos)
        if len(path) > 1:
            cat_pos = path[1]        # path[0] is where the cat is now, path[1] is its next step

    # ---- CAUGHT? ----
    if cat_pos == mouse_pos:
        print("Caught! 😿")
        mouse_pos = (1, 1)           # send both back to the start
        cat_pos = (13, 13)
    
    draw_maze(screen)
    draw_mouse(screen, mouse_pos)    # NEW
    draw_cat(screen, cat_pos)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()