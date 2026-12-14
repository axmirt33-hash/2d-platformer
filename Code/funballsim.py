
import pygame
import time
screen=pygame.display.set_mode((800,600))
g=1200

class ball:
    def __init__(self,x,y,vy,vyo,vyg):
        self.x=x
        self.y=y 
        self. vy = vy
        self.vyo=vyo
        self.vyg=vyg
    def update(self,dt):
        self.vyg+=g*dt
        self.y+=self.vyg*dt- self.vyo*dt
        if self.y>560:
            self.y=560
            self.vyo=(self.vyg - self.vyo)* 0.8
            self.vyg=0

        
    def display(self):
        
        pygame.draw.circle(screen,(255,255,255),(self.x,self.y),40)
        pygame.display.flip()
    def location(self):
        print(self.x,self.y)
balls=[]
running=True

clock=pygame.time.Clock()

while running:
    dt=clock.tick(60)/1000
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.MOUSEBUTTONDOWN:
            
            x,y=event.pos
            

            balls.append((ball(x,y,0,0,0)))
    for b in balls:
        b.update(dt)
        b.display()
        
        for i in range(len(balls)):
            for j in range(len(balls)):
                print(((balls[i].x -balls[j].x)**2 + (balls[i].y - balls[j].y)**2)**0.5)
                if ((balls[i].x-balls[j].x)**2 + (balls[i].y - balls[j].y)**2)**0.5 ==0:
                    continue
                elif ((balls[i].x-balls[j].x)**2 + (balls[i].y - balls[j].y)**2)**0.5 <=80:
                    print("collision")
                    running=False
        
    #print(clock.get_fps())

        


