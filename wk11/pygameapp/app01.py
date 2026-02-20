import pygame
pygame.init() #initiaze pygame
screen = pygame.display. set_mode( (400, 300))
running = True
while running:#game loop
    pygame.time.delay(100) #delay to contral frame rate
    pygame.display.update()