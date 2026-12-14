import pygame
import time

screen=pygame.display.set_mode((800,600))
pygame.init()

clock=pygame.time.Clock()
class ball():
    def __init__(self,x,y,vy,g):
        self.x = x
        self.y = y
        self.vy=vy
        self.g=g


    def update(self,dt):
        self.vy+=self.g*dt
        self.y+=self.vy*dt

    def display(self):
        pygame.draw.circle(screen,(255,255,255),(int(self.x),int(self.y)),40)

ball1=ball(400,300,0,1200)



running=True
while running:
    dt=clock.tick(60)/1000

    screen.fill((0,0,0))
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE:
                spacepressed=True
                
    if spacepressed:
        ball1.update(dt)
        ball1.display()
    else:
        pygame.draw.circle(screen,(255,255,255),(400,300),30)
    pygame.display.flip()

    
                

    
    print(dt)
        
