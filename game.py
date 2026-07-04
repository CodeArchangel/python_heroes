import pygame
from heroes import paint_hero_array, Hero

pygame.init()

WIDTH, HEIGHT = 1000, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

WHITE = (255, 255, 255)

running = True
heroes : list[Hero] = []
heroGabriel = Hero()
heroGabriel.type = 1
heroes.append(heroGabriel)
heroLucia = Hero()
heroLucia.type = 2
heroes.append(heroLucia)
heroLaetitia = Hero()
heroLaetitia.type = 3
heroes.append(heroLaetitia)

# boucle principale du jeu
while running:
    # tant qu'on a des évènements
    for event in pygame.event.get():
     # si on s'en va
        if event.type == pygame.QUIT:
            running = False
    
    # peindre des trucs
    screen.fill(WHITE)
    paint_hero_array(heroes, screen)
    pygame.display.flip()

pygame.quit()