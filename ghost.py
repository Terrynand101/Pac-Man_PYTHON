from config import Config as cg
from colors import Color as col
import pygame
import random
import math

class Ghost:

    fear=False

    def __init__(self):
        self.direction=(1,0)
        self.speed=cg.GHOSTS_SPEED

    def aligned(self):
        return self.form.x%cg.SIZE==0 and self.form.y%cg.SIZE==0

    def free(self, walls, w):
        future_pos=self.form.move(w[0]*cg.SIZE, w[1]*cg.SIZE)
        return future_pos.collidelist(walls) < 0
    
    def choose(self, walls, keys, pac_man):
        options=[]

        for u in keys.values():
            next=self.form.move(u[0]*cg.SIZE, u[1]*cg.SIZE)
            if u!=(-self.direction[0], -self.direction[1]) and self.free(walls, u):
                close=math.dist(next.center, pac_man)
                options.append((close, u))

        return min(options)[1]
    
    def move(self):
        self.form.x+=self.direction[0]*self.speed
        self.form.y+=self.direction[1]*self.speed

class Blinky(Ghost):
    def __init__(self):
        super().__init__()
        self.form=pygame.Rect(cg.WIDTH//2-cg.SIZE//2+40, 400, cg.SIZE, cg.SIZE)
        self.aim=0
        self.name='blinky'

    def update(self, window, walls, keys, pac_man):
        dx,dy=self.direction
        if self.aligned():
            pac=pac_man.form.move(dx*cg.SIZE*self.aim,dy*cg.SIZE*self.aim)
            self.direction=self.choose(walls, keys, pac.center)

        self.move()
        pygame.draw.rect(window, col.RED if not Ghost.fear else col.BLUE, self.form)

class Pinky(Ghost):
    def __init__(self):
        super().__init__()
        self.form=pygame.Rect(cg.WIDTH//2-cg.SIZE//2-40, 400, cg.SIZE, cg.SIZE)
        self.aim=4
        self.name='pinky'

    def update(self, window, walls, keys, pac_man):
        dx,dy=self.direction
        if self.aligned():
            pac=pac_man.form.move(dx*cg.SIZE*self.aim,dy*cg.SIZE*self.aim)
            self.direction=self.choose(walls, keys, pac.center)

        self.move()
        pygame.draw.rect(window, col.PINK if not Ghost.fear else col.BLUE, self.form)

        


    
        

