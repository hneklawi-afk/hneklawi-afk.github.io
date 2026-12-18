"""Headless native controls, collision and replay checks."""
import sys,os
from pathlib import Path
os.environ.update(SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy')
sys.path.insert(0,str(Path(__file__).parent/'space-battle'))
from main import pygame,Assets,Game
pygame.init()
w=pygame.display.set_mode((900,500))
for i,mode in enumerate(('original','fast','blue','2026')):
    game=Game(w,Assets(),mode)
    for pilot in [game.yellow,game.red]:
        for _ in range(4):pilot.shoot()
        assert len(pilot.bullets)==3
    for _ in range(30):game.update()
    game.draw()
    pygame.image.save(w,f'evidence/game{i}.png')
    for _ in range(90):game.update()
    assert game.red.health==game.yellow.health==7
    for _ in range(7):
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_q))
        game.handle_events()
        for j in range(100):game.update()
    game.draw()
    assert game.get_winner()=='Yellow Wins!' and game.best[0]==7
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_r))
    game.handle_events()
    assert game.red.health==10 and game.best[0]==7
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_ESCAPE))
    game.handle_events()
    assert not game.running
    print(mode,'passed')
pygame.quit()
