import python
import pygame
import time
import random

u=400
g=1200
clock=pygame.time.Clock()
pygame.init()
pygame.display.set_caption("2d game")
bg=pygame.image.load('bossbgupdated.png')
screen=pygame.display.set_mode((1024,768))
cr=[pygame.image.load('R1.png'),pygame.image.load('R2.png'),pygame.image.load('R3.png'),pygame.image.load('R4.png'),pygame.image.load('R5.png'),pygame.image.load('R6.png'),pygame.image.load('R7.png'),pygame.image.load('R8.png'),pygame.image.load('R9.png')]
cl=[pygame.transform.flip(img, True, False) for img in cr]
standing=pygame.image.load('standing.png')
on_ground=True

font=pygame.font.SysFont("Arial",80)
dead=False

 

class player():
    def __init__(self,x,y,vy,walkcountr,walkcountl,lastdirection):
        self.x=x
        self.y=y
        self.vy=vy
        self.walkcountr=walkcountr
        self.walkcountl=walkcountl
        self.lastdirection=lastdirection

    def move(self,direction):
        if direction=="r":
            self.x+=3
            self.walkcountr+=3
            ummr= int(self.walkcountr%(1000/9)//(100/9))
            if on_ground==True:
                screen.blit(cr[ummr-1],(self.x,self.y))
            self.lastdirection="r"

        elif direction=="l":
            self.x-=3
            self.walkcountl+=3
            if on_ground==True:
                umml= int(self.walkcountl%(1000/9)//(100/9))
                screen.blit(cl[umml-1],(self.x,self.y))
            self.lastdirection="l"

    def jump(self,dt):
        self.vy+=g*dt
        self.y+=self.vy*dt
        self.stand()

    def stand(self):
        if self.lastdirection=="r":
            screen.blit(cr[0],(self.x,self.y))
        elif self.lastdirection=="l":
            screen.blit(cl[0],(self.x,self.y))


class ball:
    def __init__(self,x,y,vy,vyo,vyg):
        self.x=x
        self.y=y
        self.vy=vy
        self.vyo=vyo
        self.vyg=vyg

    def update(self,dt):
        self.vyg+=g*dt
        self.y+=self.vyg*dt-self.vyo*dt

        if self.y>612:
            self.y=612
            self.vyo=(self.vyg-self.vyo)*0.8
            self.vyg=0

    def display(self):
        pygame.draw.circle(screen,(c1,c2,c3),(self.x,self.y),40)

    def location(self):
        print(self.x,self.y)


player1=player(512,593,0,0,0,"r")
balls=[]

running=True

while running:
    c1=random.randint(0,255)
    c2=random.randint(0,255)
    c3=random.randint(0,255)   

    dt=clock.tick(60)/1000

    screen.blit(bg,(0,0))

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

        if event.type==pygame.KEYDOWN:
            if (event.key==pygame.K_SPACE and on_ground==True and dead==False):
                player1.vy=-500
                on_ground=False

        if event.type==pygame.MOUSEBUTTONDOWN and dead==False:
            x,y=event.pos
            balls.append((ball(x,y,0,0,0)))

    if dead==False:

        if on_ground==False:
            player1.jump(dt)

        if player1.y>=593:
            on_ground=True
            player1.y=593
            player1.vy=0

        key=pygame.key.get_pressed()

        if key[pygame.K_d]:
            player1.move("r")
        elif key[pygame.K_a]:
            player1.move("l")
        else:
            player1.stand()

        for b in balls:
            b.update(dt)
            b.display()

        for b in balls:
            rect=pygame.Rect(player1.x,player1.y,30,30)

            closestx=max(rect.left,min(b.x,rect.right))
            closesty=max(rect.top,min(b.y,rect.bottom))

            if (b.x-closestx)**2+(b.y-closesty)**2<=40**2:
                dead=True

        for i in range(len(balls)):
            for j in range(i+1,len(balls)):

                distance=((balls[i].x-balls[j].x)**2+(balls[i].y-balls[j].y)**2)**0.5

                if distance<=80:
                    print("COLLISION DETECTED")

    else:
        screen.fill((0,0,0))
        text=font.render("YOU DIED",True,(255,0,0))
        screen.blit(text,(350,300))

    pygame.display.flip()

pygame.quit()
