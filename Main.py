import pygame as pg
import random

pg.init()

#variablane+
window = pg.display.set_mode((500, 800))
clock = pg.time.Clock()
loop = True
y = 400
yvel = 4
pipex = 600
pipey = -200
pipeyvar = 75

collition_rect1 = pg.Rect(75, y, 90, 50)
collition_rect2 = pg.Rect(75, y, 90, 900)
collition_rect3 = pg.Rect(75, y, 90, 900)


#images
duck = pg.image.load("Flappy Duck/Assets/Duck.png").convert_alpha()
duck = pg.transform.scale(duck, (100, 60))

bg = pg.image.load("Flappy Duck/Assets/Backdrop.png")

pipe = pg.image.load("Flappy Duck/Assets/pipe.png").convert_alpha()

#collitions
pass

#game loop
while loop == True:

    #events
    for event in pg.event.get():
        #quit
        if event.type == pg.QUIT:
            loop = False
        if event.type == pg.KEYDOWN:
            #trykk
            if event.key == pg.K_w:
                collition_rect1.y -= 100 
                y -= 100

    #vis ting på skjermen
    window.fill("white")
    window.blit(bg)
    window.blit(duck, (75, y))
    window.blit(pipe, (pipex, pipey))

    #fysikk
    y += yvel
    yvel = 3
    pipex -= 5

    if pipex < -70:
        pipex = 500
        pipeyvar = random.randint(-500, -75)
        pipey = pipeyvar
    
    collition_rect1.y += yvel
    collition_rect2.x = pipex
    collition_rect3.x = pipex
    collition_rect2.y = pipeyvar - 385
    collition_rect3.y = pipeyvar + 725

    #collitions
    pg.draw.rect(window, ("green"), collition_rect1)
    pg.draw.rect(window, ("blue"), collition_rect2)
    pg.draw.rect(window, ("red"), collition_rect3)

    if collition_rect1.colliderect(collition_rect2):
        died = True
    if collition_rect1.colliderect(collition_rect3):
        died = True

    #frames
    pg.display.flip()
    clock.tick(60)

pg.quit()