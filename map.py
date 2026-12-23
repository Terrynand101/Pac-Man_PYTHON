import pygame
from config import Config as cg
from colors import Color as col

class GameMap:

     def __init__(self, S):
          self.walls=[]
          self.points=[]
          self.powers=[]
          self.S=S
          self.color=col.BLUE
          self.color_points=col.WHITE
          self.map = [
              "################################",
              "#............#....#............#",
              '#.##.#######.#.##.#.####.#####.#',
              "#@##.......#........####.#####.#",
              "#.##.#####.#.##.###.####.#.@...#",
              "#............#...........#.#.#.#",
              "#.##.###.#.#.#.####.#.##.......#",
              "#.##.###...#...  ...#.##.#####.#",
              "#.##.#####.#.######.#.##.#####.#",
              " .##........................... ",
              "#.##.#####.#.######.##########.#",
              "#....#....@#.######............#",
              "#.##.#.#####.      .#.########.#",
              "#............######............#",
              "################################"
          ]

     def create_security_walls(self):

          self.walls.extend([
          pygame.Rect(1280, 360, self.S, self.S),
          pygame.Rect(1280, 440, self.S, self.S),
          pygame.Rect(-40, 360, self.S, self.S),
          pygame.Rect(-40, 440, self.S, self.S)
          ])

     def generate_map(self):
          for y, line in enumerate(self.map):
                 for x, c in enumerate(line):
                    r=pygame.Rect(x*self.S, y*self.S+self.S, self.S, self.S)
                    if c=='#': self.walls.append(r)
                    elif c=='.': self.points.append(r.inflate(-34,-34))
                    elif c=='@': self.powers.append(r.inflate(-20,-20))

          self.create_security_walls()
                               
                  
     def update_map(self, window):
          for wall in self.walls:
               pygame.draw.rect(window, self.color, wall)
          
          for point in self.points[:]:
               pygame.draw.rect(window, self.color_points, point)

          for power in self.powers[:]:
               pygame.draw.ellipse(window, self.color_points, power)

