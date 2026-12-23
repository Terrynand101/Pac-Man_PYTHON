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
    game_over_font = pygame.font.SysFont('arial', 100)
    pygame.mixer.music.load('sirene.mp3')
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.0)
    
   
    sounds=[pygame.mixer.Sound('10-Munch-1.wav'), pygame.mixer.Sound('11-Munch-2.wav')]
    fear_sound=pygame.mixer.Sound('medo.mp3')
    death=pygame.mixer.Sound('fail.mp3')
    eat=pygame.mixer.Sound('eat.mp3')
    victory=pygame.mixer.Sound('victory.mp3')
    start=pygame.mixer.Sound('start.mp3')
    back=pygame.mixer.Sound('back.mp3')

    fear_time=5000
    start_time=4500
    score_time=cg.FPS*1 #frames
    inicial_fear_time=None

    go=True

    
    window=pygame.display.set_mode(cg.SCREEN_SIZE)
    pygame.display.set_caption('Pac-Man Simulation')
    clock=pygame.time.Clock()

    menu=Menu(window, clock)

    keys={pygame.K_a:(-1,0), pygame.K_w: (0,-1), pygame.K_s: (0,1), pygame.K_d: (1,0)}

    vector=(-1,0)
    run=True

    while run:


        if go:

            map=GameMap(cg.SIZE)
            map.generate_map()
            pac_man=PacMan()
            sound_number=0      
            blinky=Blinky('blinky', col.RED)
            pinky=Pinky('pinky', col.PINK)
            inky=Inky('inky', col.CYAN)
            clyde=Clyde('clyde', col.ORANGE)
        
            lives=[LivesPacMan(cg.SIZE), LivesPacMan(cg.SIZE*2), LivesPacMan(cg.SIZE*3)]
        
            eaten_ghosts=[]
            ghosts_pontuations=[]
            ghosts=[blinky, pinky, inky, clyde]
            go=False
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
                    if event.key==pygame.K_ESCAPE and (pac_man.lives==0 or pac_man.victory):
                        go=True

            if go: break
                        
            window.fill(col.BLACK)
            map.update_map(window)

            if pac_man.lives>0 and not pac_man.victory:

                now=pygame.time.get_ticks()

                for live in lives:
                    live.draw(window)

                if now - last_start_time >= start_time:
                    if len(lives)==pac_man.lives:
                        lives.pop()

                    if len(eaten_ghosts)>0 or not Ghost.fear:
                        pygame.mixer.music.set_volume(1)
            
                    pac_man.update(window, map.walls, vector)

                    for ghost in eaten_ghosts[:]:
                        ghost.return_to_spawn(window, map.walls, keys, ghost.x, ghost.y)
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
                
                    
                        if pac_man.form.inflate(-16,-16).colliderect(ghost.form):
                            
                            if ghost.fear:
                                cx, cy=pac_man.form.center
                                eat.play()
                                pac_man.score+=200*pac_man.factor
                                ghosts_pontuations.append([200*pac_man.factor, score_time, cx, cy])
                                pac_man.factor*=2
                                eaten_ghosts.append(ghost)
                                ghosts.remove(ghost)
                                ghost.eaten=True
                        
                            else:
                                pygame.mixer.music.set_volume(0.0)
                                death.play()
                                
                                pac_man.dead=True

                    for pontuations in ghosts_pontuations[:]:
                        if pontuations[1]>0:
                            window.blit(font.render(f'{pontuations[0]}', True, col.WHITE), [pontuations[2], pontuations[3]])
                            pontuations[1]-=1
                        else:
                            ghosts_pontuations.remove(pontuations)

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
                                ghost.fear=True
                            fear_sound.play()
                            pac_man.score+=50
                            map.powers.pop(j)
                            Ghost.fear=True
                            pac_man.factor=1
                            inicial_fear_time=pygame.time.get_ticks()

                    if Ghost.fear:
                        if now - inicial_fear_time >= fear_time:
                            for ghost in ghosts[:]:
                                ghost.fear=False

                    if not map.points and not map.powers:
                        pygame.mixer.music.set_volume(0.0)
                        victory.play()
                        pac_man.victory=True

                    if pac_man.dead:
                        pac_man.dead=False
                        pac_man.form.x=cg.WIDTH//2-cg.SIZE//2
                        pac_man.form.y=520
                        pac_man.lives-=1
                        pac_man.direction=(-1,0)
                        Ghost.fear=False
                        ghosts.clear()
                        eaten_ghosts.clear()
                        ghosts=[blinky, pinky, inky, clyde]
                        eaten_ghosts=[]
                        for ghost in ghosts[:]:
                            ghost.form.x=ghost.x
                            ghost.form.y=ghost.y
                            ghost.fear=False
                            ghost.eaten=False
                            

                        break
            

            elif pac_man.lives==0:
                game_over = game_over_font.render("GAME OVER", True, col.RED)
                game_over_rect = game_over.get_rect(center=(cg.WIDTH//2, cg.HEIGHT//2))

                window.blit(game_over, game_over_rect)

            elif pac_man.victory:
                victory = game_over_font.render("VICTORY", True, col.YELLOW)
                victory_rect = victory.get_rect(center=(cg.WIDTH//2, cg.HEIGHT//2))

                window.blit(victory, victory_rect)

            window.blit(font.render(f'{pac_man.score}', True, col.WHITE), [35,15])
            clock.tick(cg.FPS)

            pygame.display.flip()

pygame.quit()

if __name__=='__main__':
    game()









