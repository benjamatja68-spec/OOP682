import pygame
pygame.init() #initiaze pygame
screen = pygame.display. set_mode( (400, 300))
running = True
sara_sheet = pygame.image.load("sara/sara-cal2.png")
sara_rect = pygame.Rect(0, 0, 34, 56)
sara_pos = pygame.Rect(50, 50, 34, 56)
clock = pygame.time.Clock() 
while running:# game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runnung = False
    key = pygame. key.get_pressed()
    if key[pygame.K_RIGHT] and sara_pos.x+sara_rect.width < 400:
        sara_pos.x += 5
    elif key[pygame.K_LEFT] and sara_pos.x > 0:
        sara_pos.x -= 5
    elif key[pygame.K_DOWN] and sara_pos.y+sara_rect.height < 300:
        sara_pos.y += 5
    elif key[pygame.K_UP] and sara_pos.y > 0:
        sara_pos.y -= 5

    #if event.type == pygame.KEYDOWN:
        #if event.key == pygame.K_RIGHT:
           #     sara_pos.x += 5
       # elif event.key == pygame.K_RIGHT:
              #event.key == pygame.K_DOWN:
               # sara_pos.x += 5
        #elif event.key == pygame.K_UP:
                #sara_pos.x -= 5
    clock.tick(90)
    screen.fill((255, 255, 255))
    font = pygame.font.SysFont("Arial", 36)
    text = font.render(f'FPS: {clock.get_fps()}', True, (0, 0, 0))
    screen.blit(sara_sheet, sara_rect, sara_pos)
    screen.blit(text, (300, 230))
    pygame.display.update()
pygame.quit()