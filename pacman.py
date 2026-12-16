import pygame
from colors import Color as col
from config import Config as cg


class PacMan:
    def __init__(self):
        self.form=pygame.Rect(cg.WIDTH//2-cg.SIZE//2, 520, cg.SIZE, cg.SIZE)
        self.color=col.YELLOW
        self.direction=(-1,0)
        self.score=0
        self.dead=False
        self.victory=False
        self.factor=1

    def free(self, walls, w):
        future_pos=self.form.move(w[0]*cg.SIZE, w[1]*cg.SIZE)
        return future_pos.collidelist(walls) < 0

    def aligned(self):
        return self.form.x%cg.SIZE==0 and self.form.y%cg.SIZE==0

    def move(self):
        self.form.x+=self.direction[0]*cg.PACMAN_SPEED
        self.form.y+=self.direction[1]*cg.PACMAN_SPEED

    def update(self, window, walls, vector):

      
        if self.aligned() and self.free(walls, vector):
                self.direction=vector
        if not self.aligned() or self.free(walls, self.direction):
                self.move()

        dx,dy=self.direction
        cx,cy=self.form.center

        t=pygame.time.get_ticks()//40%3*8
        p1=(cx+dx*20-dy*t, cy+dy*20+dx*t)
        p2=(cx+dx*20+dy*t, cy+dy*20-dx*t)


        pygame.draw.ellipse(window, self.color, self.form)
        pygame.draw.polygon(window, col.BLACK, [(cx,cy),p1,p2])

class MenuPacMan(PacMan):
    def __init__(self):
        super().__init__()
        self.form= self.form=pygame.Rect(cg.WIDTH, 520, cg.SIZE*2, cg.SIZE*2)

    def update(self, window):

        self.move()
        
        dx,dy=self.direction
        cx,cy=self.form.center

        t=pygame.time.get_ticks()//40%4*16
        p1=(cx+dx*40-dy*t, cy+dy*40+dx*t)
        p2=(cx+dx*40+dy*t, cy+dy*40-dx*t)


        pygame.draw.ellipse(window, self.color, self.form)
        pygame.draw.polygon(window, col.BLACK, [(cx,cy),p1,p2])
     

     

        
