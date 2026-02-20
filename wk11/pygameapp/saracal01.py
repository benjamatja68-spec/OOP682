import pygame
pygame.init() #initiaze pygame
screen = pygame.display. set_mode( (400, 300))
running = True
sara = pygame.image.load("sara/sara-cal1.png")
clock = pygame.time.Clock() #create a clock object to control frame rate
while running:# game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runnung = False
    clock.tick(90)
    screen.fill((255, 255, 255))
    font = pygame.font.SysFont("Arial", 36)
    text = font.render(f'FPS: {clock.get_fps()}', True, (0, 0, 0))
    screen.blit(sara,(50, 50))
    screen.blit(text, (300, 230))
    pygame.display.update()
pygame.quit()