import pygame
from config import Config as cg
from colors import Color as col

class GameMap:

     def __init__(self, S):
          self.walls=[]
          self.points=[]
          self.powers=[]
          self.S=S
          self.map = [
              "################################",
              "#............#....#............#",
              '#.##.#######.#.##.#.####.#####.#',
              "#@##.......#........####.#####.#",
              "#.##.#####.#.##.###.####.#.@.#.#",
              "#............#...........#.#.#.#",
              "#.##.###.#.#.#.####.#.##.......#",
              "#.##.###...#........#.##.#####.#",
              "#.##.#####.#.######.#.##.#####.#",
              "#.##...........................#",
              "#.##.#####.#.######.##########.#",
              "#....#....@#.######............#",
              "#.##.#.#####...  ...#.########.#",
              "#............######............#",
              "################################"
          ]
     

     def generate_map(self):
          for y, line in enumerate(self.map):
                 for x, c in enumerate(line):
                    r=pygame.Rect(x*self.S, y*self.S+self.S, self.S, self.S)
                    if c=='#': self.walls.append(r)
                    elif c=='.': self.points.append(r.inflate(-34,-34))
                    elif c=='@': self.powers.append(r.inflate(-20,-20))
                    #elif c=='*': self.walls.append(pygame.Rect(x*self.S, y*self.S+self.S, self.S, self.S//2))
                               
                  
     def update_map(self, window):
          for wall in self.walls:
               pygame.draw.rect(window, col.BLUE, wall)
          
          for point in self.points[:]:
               pygame.draw.rect(window, col.WHITE, point)

          for power in self.powers[:]:
               pygame.draw.ellipse(window, col.WHITE, power)

