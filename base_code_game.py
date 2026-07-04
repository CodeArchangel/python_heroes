import pygame

pygame.init()

WIDTH, HEIGHT = 1000, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

WHITE = (255, 255, 255)

running = True

# boucle principale du jeu
while running:
    # tant qu'on a des évènements
    for event in pygame.event.get():
     # si on s'en va
        if event.type == pygame.QUIT:
            running = False
    
    # peindre des trucs
    screen.fill(WHITE)
    pygame.display.flip()

pygame.quit()