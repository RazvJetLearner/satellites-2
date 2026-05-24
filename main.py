import pgzrun
from random import randint
from time import time

WIDTH = 800
HEIGHT = 600

sattelites = []
lines = []
next_satelite = 0


start_time = 0
total_time = 0
end_time = 0

number_of_satellites = 0

def create_satellites():
    global sattelites
    global start_time
    for count in range(0, number_of_satellites):
        sattelite = Actor('satellite')
        sattelite.pos = randint(40, WIDTH-40), randint(40, HEIGHT-40)
        sattelites.append(sattelite)
    start_time = time()


def draw():
    global sattelites
    global sattelite
    global total_time
    number = 1

    screen.blit('background', (0,0))

    for sattelite in sattelites:
        screen.draw.text(str(number), (sattelite.pos[0], sattelite.pos[1]+20))
        sattelites.draw()
        number = number + 1
    
    for line in lines:
        screen.draw.line(line[0], line[1], (255, 255, 255))
    
    if next_satelite < number_of_satellites:
        total_time = time() - start_time
        screen.draw.text(str(round(total_time,1)), (10,10), fontsize = 30)
    
    else:
        screen.draw.text(str(round(total_time,1)), (10,10), fontsize = 30)


def update():
    pass 

def on_mouse_down(pos):
    global lines, next_satelite

    if next_satelite < number_of_satellites:
        if sattelites[next_satelite].collidepoint(pos):
            if next_satelite:
                lines.append((sattelites[next_satelite-1].pos, sattelites[next_satelite].pos))
            next_satelite = next_satelite + 1
        else:
            lines = []
            next_satelite = 0

create_satellites()

pgzrun.go()