import pygame,time
pygame.init()
W,H=1920,1080
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("My Birthday")
house=pygame.image.load("houseparty.png")
house=pygame.transform.scale(house,(W,H))
gift=pygame.transform.scale(pygame.image.load("gift.png"),(200,200))
cake=pygame.image.load("cake.png")
while True:
    screen.blit(house,(0,0))
    pygame.display.update()
    time.sleep(1)
    screen.blit(gift,(W/2-300,H/2-200))
    pygame.display.update()
    time.sleep(1)
    screen.blit(cake,(W/2-300,H/2))
    pygame.display.update()
    time.sleep(1)
    screen.blit(gift,(W/4,H-300))
    pygame.display.update()
    time.sleep(1)
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()