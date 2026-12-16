def movement(player_x, player_y, speed, radius, WIDTH, HEIGHT):
    keys_pressed = pygame.key.get_pressed()
    if keys_pressed[pygame.K_w]:
        player_y -= speed
    if keys_pressed[pygame.K_s]:
        player_y += speed
    if keys_pressed[pygame.K_a]:
        player_x -= speed
    if keys_pressed[pygame.K_d]:
        player_x += speed
    if player_x-radius<0:
        player_x = 0+radius
    if player_x+radius>WIDTH:
        player_x = WIDTH-radius
    if player_y-radius<0:
        player_y = 0+radius
    if player_y+radius>HEIGHT:
        player_y = HEIGHT-radius
    return player_x,player_y

#in main_game.py ensure you have the following under game state updates:
#player_x, player_y=movement.movement(player_x, player_y, speed, radius, WIDTH, HEIGHT)
