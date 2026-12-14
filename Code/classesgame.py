import pygame
import time
u=400
g=1200
clock=pygame.time.Clock()
pygame.display.set_caption("2d game")
bg=pygame.image.load('bossbgupdated.png')
screen=pygame.display.set_mode((1024,768))
cr=[pygame.image.load('R1.png'),pygame.image.load('R2.png'),pygame.image.load('R3.png'),pygame.image.load('R4.png'),pygame.image.load('R5.png'),pygame.image.load('R6.png'),pygame.image.load('R7.png'),pygame.image.load('R8.png'),pygame.image.load('R9.png')]
cl=[pygame.transform.flip(img, True, False) for img in cr]
standing=pygame.image.load('standing.png')
on_ground=True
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
        # screen.blit(standing,(self.x,self.y))
        
        pygame.display.flip()
    def stand(self):
         if self.lastdirection=="r":
             screen.blit(cr[0],(self.x,self.y))
         elif self.lastdirection=="l":
             screen.blit(cl[0],(self.x,self.y))
        #  else:
        #      screen.blit(cr[0],(self.x,self.y))
    



player1=player(512,593,0,0,0,"r")


running =True
while running:
    
    dt=clock.tick(60)/1000

    screen.blit(bg,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if (event.key==pygame.K_SPACE and on_ground==True):
                player1.vy=-500
                player1.jump(dt)
                
                on_ground=False
    if on_ground==False:
        player1.jump(dt)
    if player1.y>=593:
        on_ground=True
        player1.y=593

    key=pygame.key.get_pressed()
    if key[pygame.K_d]:
        player1.move("r")
    elif key[pygame.K_a]:
        player1.move("l")
    else:
        player1.stand()
        

        
    pygame.display.flip()
    
        


