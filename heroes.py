from pygame import Surface
import pygame
from pygame.color import Color
import math
from typing import IO, Callable, Sequence, Tuple, Union
RGBAOutput = Tuple[int, int, int, int]
ColorValue = Union[Color, int, str, Tuple[int, int, int], RGBAOutput, Sequence[int]]

# BATMAN
BAT_GREY = (35,35,35)
BAT_BELT = (230,190,20)
BAT_HELMET = (5,5,5)
BAT_WHITE = (255,255,255)

# JOKER
JOKER_FACE = (230,230,230)
JOKER_SUIT = (76,0,153)
JOKER_EYES = (1,1,1)
JOKER_HAIR = (20, 255, 20)
JOKER_MOUTH = (255,20,20)

# IRONMAN
IRONMAN_RED = (170, 25, 35)
IRONMAN_GOLD = (196, 155, 60)
IRONMAN_EYES = (102, 204, 255)

class Hero:
    type: int = 0

    def paint(self, screen):
        match self.type:
            case 1:
                print("Voix grave: I am the Batman")
                paintBatman(screen)
            case 2:
                print("Voix folle: why so serious?")
                paintJoker(screen, 200, 200)
            case 3:
                print("Genius, billionaire, irresistible philanthrope")
                paintIronman(screen, 400,400)
            case _: 
                print("Not everyone who wears a cape is a hero.")

def say_hello():
    print(f"Hello")

def paint_hero_array(heroes:
    list[Hero] | None = None, screen: Surface | None = None):
    if heroes is None:
        heroes = []
    if not heroes:
        print("No hero available")
        return
    for hero in heroes:
        print(f"Hero found of type {hero.type}")
        hero.paint(screen)

def paintIronman(screen: Surface| None = None, x: int = 0, y: int = 0):
    # peindre un rectangle jaune puis un point rouge, peindre un grand rectangle rouge puis un point bleu
    pygame.draw.rect(screen, IRONMAN_GOLD, (x, y, 50, 50))
    pygame.draw.rect(screen, IRONMAN_RED, (x+20, y, 10, 7))
    # EYES
    pygame.draw.rect(screen, IRONMAN_EYES, (x+10, y+20, 7, 7))
    pygame.draw.rect(screen, IRONMAN_EYES, (x+33, y+20, 7, 7))
    # BODY
    pygame.draw.rect(screen, IRONMAN_RED, (x, y+50, 50, 50))
    pygame.draw.rect(screen, IRONMAN_RED, (x+10, y+47, 30, 3))
    # ARC REACTOR
    pygame.draw.circle(screen, IRONMAN_EYES, (x+25, y+60), 5)

def paintBatCape(screen: Surface| None = None, color: ColorValue = BAT_WHITE, x: int = 0, y: int = 0):
    pygame.draw.polygon(screen, BAT_HELMET, [(x+55,y+35), (x+55, y+80), (x+85, y+80)])

def paintBatman(screen: Surface| None = None, x: int = 0, y: int = 0):
    # corps
    pygame.draw.rect(screen, BAT_GREY, (x+10,y+10,45,80))
    # cape
    paintBatCape(screen, BAT_HELMET, x, y)
    # ceinture
    pygame.draw.rect(screen, BAT_BELT, (x+8,y+60,47,9))
    # oreilles
    pygame.draw.polygon(screen, BAT_HELMET, [(10,y+10), (20,y+1), (30,y+10)], 8)
    pygame.draw.polygon(screen, BAT_HELMET, [(35,y+10), (45,y+1), (55,y+10)], 8)
    # yeux
    pygame.draw.polygon(screen, BAT_WHITE, [(10,y+30), (20,y+35), (30,y+30)], 4)
    pygame.draw.polygon(screen, BAT_WHITE, [(35,y+30), (45,y+35), (55,y+30)], 4)

def paintJoker(screen: Surface| None = None, x: int = 0, y: int = 0):
    JOKER_WIDTH = 100
    # corps
    pygame.draw.rect(screen, JOKER_SUIT, (x,y,JOKER_WIDTH,160))
    # visage
    pygame.draw.rect(screen, JOKER_FACE, (x,y+15,JOKER_WIDTH,50))
    # sourire
    pygame.draw.arc(
        screen,
        JOKER_MOUTH,
        (x +30, y + 35, 40, 30),
        math.radians(160),
        math.radians(20),
        4
    )
    # yeux
    pygame.draw.rect(screen, JOKER_EYES, (x + 20,y + 30,10,10))
    pygame.draw.rect(screen, JOKER_EYES, (x + JOKER_WIDTH - 30,y + 30,10,10))
    # cheveux
    pygame.draw.rect(screen, JOKER_HAIR, (x,y,JOKER_WIDTH,14))
    # boutons
    pygame.draw.rect(screen, JOKER_HAIR, (x + 50,y + 90 + 10,10,10))
    pygame.draw.rect(screen, JOKER_HAIR, (x + 50,y + 120,10,10))
    pygame.draw.rect(screen, JOKER_HAIR, (x + 50,y + 140,10,10))
    