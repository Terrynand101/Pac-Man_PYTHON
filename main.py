import pygame
from config import Config as cg
from colors import Color as col
from map import GameMap 
from pacman import PacMan
import random
from ghost import Ghost, Blinky, Pinky

def game():

    pygame.init()
    font = pygame.font.SysFont('consolas', 25)
    pygame.mixer.music.load('sirene.mp3')
    pygame.mixer.music.play(-1)
    sounds=[pygame.mixer.Sound('10-Munch-1.wav'), pygame.mixer.Sound('11-Munch-2.wav')]
    fear_sound=pygame.mixer.Sound('medo.mp3')
    death=pygame.mixer.Sound('fail.mp3')
    sound_number=0
   
   
    window=pygame.display.set_mode(cg.SCREEN_SIZE)
    pygame.display.set_caption('Pac-Man Simulation')
    clock=pygame.time.Clock()

    map=GameMap(cg.SIZE)
    map.generate_map()
    pac_man=PacMan()
    blinky=Blinky()
    pinky=Pinky()

    ghosts=[blinky, pinky]

    keys={pygame.K_a:(-1,0), pygame.K_w: (0,-1), pygame.K_s: (0,1), pygame.K_d: (1,0)}

    vector=(-1,0)
    run=True

    while run:
        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.KEYDOWN:
                if event.key in keys:
                    vector=keys[event.key]

        window.fill(col.BLACK)
        map.update_map(window)
        if not pac_man.dead:
            pac_man.update(window, map.walls,vector)
            blinky.update(window, map.walls, keys, pac_man)
            pinky.update(window, map.walls, keys, pac_man)
        

            for ghost in ghosts:
                
                i=pac_man.form.collidelist(map.points)
                j=pac_man.form.collidelist(map.powers)

                if pac_man.form.inflate(-16,-16).colliderect(ghost.form):
                    pygame.mixer.music.set_volume(0.0)
                    death.play()
                    pac_man.dead=True

                if(pac_man.form.colliderect(map.points[i])):
                    sounds[sound_number%2].play()
                    sound_number+=1
                    pac_man.score+=10
                    map.points.pop(i)

                if(pac_man.form.colliderect(map.powers[j])):
                    sounds[sound_number%2].play()
                    fear_sound.play()
                    pac_man.score+=50
                    map.powers.pop(j)
                    Ghost.fear=True
                    


        
        window.blit(font.render(f'{pac_man.score}', True, col.WHITE), [35,15])
        clock.tick(cg.FPS)

        pygame.display.flip()

    pygame.quit()

if __name__=='__main__':
    game()









