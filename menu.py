import pygame
from config import Config as cg
from colors import Color as col
from map import GameMap 
from pacman import MenuPacMan

class Menu:

    def __init__(self, window, clock):
        self.window=window
        self.clock=clock
        self.title='MY PAC-MAN'
        self.titel_font=pygame.font.SysFont('consolas', 60)
        self.pacs=[MenuPacMan()]

    def draw(self):
        self.window.fill(col.BLACK)

        self.pacs[0].update(self.window)
        if self.pacs[0].form.right < 0:
            self.pacs.pop()
            self.pacs=[MenuPacMan()]
            
        title = self.titel_font.render(self.title, True, col.YELLOW)
        title_rect = title.get_rect(center=(cg.WIDTH//2, cg.HEIGHT//2))

        self.window.blit(title, title_rect)

    def run(self):
        run=True
        while run:
            self.draw()
            for event in pygame.event.get():
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_SPACE:
                        return True
                if event.type==pygame.QUIT:
                    run=False

            pygame.display.flip()
            self.clock.tick(cg.FPS)

        pygame.quit()

                    
        
        