import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
h=500
w=500
bg=pygame.transform.scale(pygame.image.load("game.jpg").convert(),(w,h))
pygame.display.set_caption("Game")
screen.fill("pink")
done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    screen.blit(bg,(0,0))
    pygame.display.flip()
pygame.quit()
    