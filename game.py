import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))   # window size
pygame.display.set_caption("Escape the Cat")
clock = pygame.time.Clock()

running = True
while running:                          # the game loop: repeats every frame
    for event in pygame.event.get():
        if event.type == pygame.QUIT:   # clicking X closes the game
            running = False

    screen.fill((30, 30, 30))           # dark grey background
    pygame.display.flip()               # show the frame on screen
    clock.tick(60)                      # 60 frames per second

pygame.quit()