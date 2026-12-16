import pygame
from config import Config as cg
from colors import Color as col
from map import GameMap 
from pacman import PacMan, LivesPacMan
import random
from ghost import Ghost, Blinky, Pinky, Inky, Clyde
from menu import Menu


def game():

    pygame.init()
    font = pygame.font.SysFont('consolas', 25)
    pygame.mixer.music.load('sirene.mp3')
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.0)
    
   
    sounds=[pygame.mixer.Sound('10-Munch-1.wav'), pygame.mixer.Sound('11-Munch-2.wav')]
    fear_sound=pygame.mixer.Sound('medo.mp3')
    death=pygame.mixer.Sound('fail.mp3')
    eat=pygame.mixer.Sound('eat.mp3')
    victory=pygame.mixer.Sound('victory.mp3')
    start=pygame.mixer.Sound('start.mp3')
    sound_number=0
    fear_time=5000
    start_time=4500
    score_time=2000
    inicial_fear_time=None

    last_eat_time=pygame.time.get_ticks()
    
    window=pygame.display.set_mode(cg.SCREEN_SIZE)
    pygame.display.set_caption('Pac-Man Simulation')
    clock=pygame.time.Clock()

    menu=Menu(window, clock)

    map=GameMap(cg.SIZE)
    map.generate_map()
    pac_man=PacMan()
    blinky=Blinky()
    pinky=Pinky()
    inky=Inky()
    clyde=Clyde()

    lives=[LivesPacMan(cg.SIZE), LivesPacMan(cg.SIZE*2), LivesPacMan(cg.SIZE*3)]

    eaten_ghosts=[]
    ghosts=[blinky, pinky, inky, clyde]

    keys={pygame.K_a:(-1,0), pygame.K_w: (0,-1), pygame.K_s: (0,1), pygame.K_d: (1,0)}

    vector=(-1,0)
    run=True

    while run:
       
        menu.run()
        start.play()
        last_start_time=pygame.time.get_ticks()

        while run:
            for event in pygame.event.get():

                if event.type==pygame.QUIT:
                    run=False
                if event.type==pygame.KEYDOWN:
                    if event.key in keys:
                        vector=keys[event.key]

            window.fill(col.BLACK)
            map.update_map(window)
            if not pac_man.dead and not pac_man.victory:

                now=pygame.time.get_ticks()

                for live in lives:
                    live.draw(window)

                if now - last_start_time >= start_time:
                    if len(lives)==3:
                        lives.pop()

                    pygame.mixer.music.set_volume(2)
            
                    pac_man.update(window, map.walls, vector)

                    for ghost in eaten_ghosts[:]:
                        ghost.return_to_spawn(map.walls, keys, ghost.x, ghost.y)
                        if not ghost.eaten:
                            ghosts.append(ghost)
                            eaten_ghosts.remove(ghost)

                    for ghost in ghosts[:]:

                        if ghost.name in ['inky']:
                            ghost.update(window, map.walls, keys, pac_man, blinky)
                        elif ghost.name in ['clyde']:
                            ghost.update(window, map.walls, keys)
                        else:
                            ghost.update(window, map.walls, keys, pac_man)
                
                    
                        if pac_man.form.inflate(-64,-64).colliderect(ghost.form):
                            
                            if Ghost.fear:
                                cx, cy=pac_man.form.center
                                last_eat_time=pygame.time.get_ticks()
                                eat.play()
                                pac_man.score+=200*pac_man.factor
                                pac_man.factor*=2
                                eaten_ghosts.append(ghost)
                                ghosts.remove(ghost)
                                ghost.eaten=True
                               
                               
                            else:
                                pygame.mixer.music.set_volume(0.0)
                                death.play()
                                pac_man.dead=True


                        if (now - last_eat_time <= score_time) and Ghost.fear:
                            window.blit(font.render(f'{200*(pac_man.factor//2)}', True, col.WHITE), [cx, cy])


                    i, j = pac_man.form.collidelist(map.points), pac_man.form.collidelist(map.powers)

                    if i>=0:
                
                        if(pac_man.form.colliderect(map.points[i])):
                            sounds[sound_number%2].play()
                            sound_number+=1
                            pac_man.score+=10
                            map.points.pop(i)

                    if j>=0:

                        if(pac_man.form.colliderect(map.powers[j])):
                            for ghost in ghosts:
                                ghost.direction=(-ghost.direction[0], -ghost.direction[1])
                            fear_sound.play()
                            pac_man.score+=50
                            map.powers.pop(j)
                            Ghost.fear=True
                            pac_man.factor=1
                            inicial_fear_time=pygame.time.get_ticks()

                    if Ghost.fear:
                        if now - inicial_fear_time >= fear_time:
                            Ghost.fear=False

                    if not map.points and not map.powers:
                        pygame.mixer.music.set_volume(0.0)
                        victory.play()
                        pac_man.victory=True
                        
                        
                window.blit(font.render(f'{pac_man.score}', True, col.WHITE), [35,15])
                clock.tick(cg.FPS)

            pygame.display.flip()

pygame.quit()

if __name__=='__main__':
    game()









