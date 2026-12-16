import pygame
import movement

pygame.init()
in_boundary=True
WIDTH = 700
HEIGHT = 600
SIZE = (WIDTH, HEIGHT)
screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables
circle_colour1=0
circle_colour2=0
circle_colour3=0
player_x = 200
player_y = 200
speed=5
radius=30
scene="menu"

# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # GAME STATE UPDATES
    # Line 33 is for movement
    player_x, player_y=movement.movement(player_x, player_y, speed, radius, WIDTH, HEIGHT)
    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command
    #Main protagonist that is being controled is the following circle:
    pygame.draw.circle(screen, (circle_colour1, circle_colour2, circle_colour3), (player_x, player_y), radius)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    # ---------------------------
pygame.quit()
