from config import Config as cg
from colors import Color as col
import pygame
import random
import math

class Ghost:

    fear=False
    
    def __init__(self,name, color):
        self.direction=(0,0)
        self.speed=cg.GHOSTS_SPEED 
        self.eaten=False
        self.fear=False
        self.name=name
        self.color=color

    def change_speed(self):
        if self.aligned():
            if self.fear and not self.eaten: self.speed=cg.GHOSTS_SPEED//2
            elif self.eaten: self.speed=cg.GHOSTS_SPEED*2
            else: self.speed=cg.GHOSTS_SPEED

    def teleport(self):

        if self.form.left > 1280:
            self.form.right=0

        if self.form.right < 0:
                self.form.left=1280

        
    def return_to_spawn(self, window, walls, keys, x, y):
        if self.aligned():
            options=[]
           
            for u in keys.values():
                next=self.form.move(u[0]*cg.SIZE, u[1]*cg.SIZE)
                if u!=(-self.direction[0], -self.direction[1]) and self.free(walls, u):
                    close=math.dist(next.center, (x, y))
                    options.append((close, u))

            self.direction = min(options)[1]

        if self.form.x==x and self.form.y==y:
            self.eaten=False
            self.fear=False
            self.speed=cg.GHOSTS_SPEED
            return 

        self.move()
        self.change_speed()
        pygame.draw.rect(window, col.WHITE, self.form.inflate(-20,-20))
            

    def aligned(self):
        return self.form.x%cg.SIZE==0 and self.form.y%cg.SIZE==0

    def free(self, walls, w):
        future_pos=self.form.move(w[0]*cg.SIZE, w[1]*cg.SIZE)
        return future_pos.collidelist(walls) < 0

    def choose_generic(self, walls, keys):
           
        options=[]
    
        for u in keys.values():
            if u!=(-self.direction[0], -self.direction[1]) and self.free(walls, u):
                options.append(u)
    
        return random.choice(options)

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

    def draw(self, window):
        if not self.eaten:
            pygame.draw.rect(window, self.color if not self.fear else col.LIGHT_BLUE, self.form)
        


    
class Blinky(Ghost):
    def __init__(self, name, color):
        super().__init__(name, color)
        self.x=cg.SIZE
        self.y=cg.SIZE*2
        self.form=pygame.Rect(cg.SIZE, cg.SIZE*2, cg.SIZE, cg.SIZE)
        self.aim=0
       

    def update(self, window, walls, keys, pac_man):
        if not self.eaten:
            dx,dy=pac_man.direction
            if not self.fear:
                if self.aligned():
                    pac=pac_man.form.move(dx*cg.SIZE*self.aim,dy*cg.SIZE*self.aim)
                    self.direction=self.choose(walls, keys, pac.center)
            else:
                if self.aligned():
                    self.direction=self.choose_generic(walls, keys)

            self.teleport()
            self.change_speed()
            self.move()
            self.draw(window)

         

class Pinky(Ghost):
    def __init__(self, name, color):
        super().__init__(name, color)
        self.x=cg.SIZE*30
        self.y=cg.SIZE*2
        self.form=pygame.Rect(cg.SIZE*30, cg.SIZE*2, cg.SIZE, cg.SIZE)
        self.aim=4
        

    def update(self, window, walls, keys, pac_man):
        if not self.eaten:
            dx,dy=pac_man.direction
            if not self.fear:
                if self.aligned():
                    pac=pac_man.form.move(dx*cg.SIZE*self.aim,dy*cg.SIZE*self.aim)
                    self.direction=self.choose(walls, keys, pac.center)
            else:
                if self.aligned():
                    self.direction=self.choose_generic(walls, keys)

            self.teleport()
            self.change_speed()
            self.move()
            self.draw(window)

          
       
class Inky(Ghost):
    def __init__(self, name, color):
        super().__init__(name, color)
        self.x=cg.SIZE
        self.y=cg.SIZE*14
        self.form=pygame.Rect(cg.SIZE, cg.SIZE*14, cg.SIZE, cg.SIZE)
        self.aim=2
        
    def debug(self, walls, keys, pac_man, blinky):

        '''Show the target of Inky'''

        options=[]
        target=(0,0)
        next=None
        for u in keys.values():
            next=self.form.move(u[0]*cg.SIZE, u[1]*cg.SIZE)
            if u!=(-self.direction[0], -self.direction[1]) and self.free(walls, u):

                target=(2*(pac_man.centerx)-blinky.form.centerx, 2*(pac_man.centery)-blinky.form.centery)

                close=math.dist(next.center, target)

                options.append((close, u))

        return target

    def choose_inky(self, walls, keys, pac_man, blinky):
        options=[]
        target=(0,0)
        for u in keys.values():
            next=self.form.move(u[0]*cg.SIZE, u[1]*cg.SIZE)
            if u!=(-self.direction[0], -self.direction[1]) and self.free(walls, u):
                  
                target=(2*(pac_man.centerx)-blinky.form.centerx, 2*(pac_man.centery)-blinky.form.centery)

                close=math.dist(next.center, target)

                options.append((close, u))

        return min(options)[1]

    def update(self, window, walls, keys, pac_man, blinky):
        if not self.eaten:
            dx,dy=pac_man.direction
            if not self.fear:
                #a=self.debug(walls, keys, pac_man.form.move(dx*cg.SIZE*self.aim,dy*cg.SIZE*self.aim), blinky)
                #pygame.draw.line(window, col.RED, a, self.form.move(self.direction[0]*cg.SIZE, self.direction[1]*cg.SIZE).center, 4)
                if self.aligned():
                    pac=pac_man.form.move(dx*cg.SIZE*self.aim,dy*cg.SIZE*self.aim)
                    self.direction=self.choose_inky(walls, keys, pac, blinky)
            else:
                if self.aligned():
                    self.direction=self.choose_generic(walls, keys)

            self.teleport()
            self.change_speed()
            self.move()
            self.draw(window)

           
       
            
       
class Clyde(Ghost):
    def __init__(self, name, color):
        super().__init__(name, color)
        self.x=cg.SIZE*30
        self.y=cg.SIZE*14
        self.form=pygame.Rect(cg.SIZE*30, cg.SIZE*14, cg.SIZE, cg.SIZE)
       

    def update(self, window, walls, keys):

        if not self.eaten:

            if not self.fear:
                if self.aligned():
                    self.direction=self.choose_generic(walls, keys)

            else:
                if self.aligned():
                    self.direction=self.choose_generic(walls, keys)

            self.teleport()
            self.change_speed()
            self.move()
            self.draw(window)

           
        
        

        




        


    
        

