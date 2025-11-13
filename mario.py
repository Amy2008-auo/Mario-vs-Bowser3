import pyautogui,time,pygame,random
pygame.init()
W,H=pyautogui.size()
canvas=pygame.display.set_mode((W,H))
pygame.display.set_caption("Mario vs Bowser")
bg=pygame.transform.scale(pygame.image.load("mariobg.jpg"),(W,H))
mw,mh=200,250
bw,bh=200,300
bowser=pygame.transform.scale(pygame.image.load("bowser.png"),(bw,bh))
mario=pygame.transform.scale(pygame.image.load("mario1.png"),(mw,mh))
shell_img=pygame.transform.scale(pygame.image.load("shell.png"),(50,50))
ring_img=pygame.transform.scale(pygame.image.load("ring.png"),(50,50))
bowser=pygame.transform.rotate(bowser,-0)
mario=pygame.transform.rotate(mario,0)
border=pygame.Rect(W/2-10,0,20,H)
mhit=pygame.USEREVENT+1
bhit=pygame.USEREVENT+2
font1=pygame.font.SysFont("Adiro",30)
font2=pygame.font.SysFont("Adiro",80)
gamestate="start"

def display(ring,shell,mbullet,bbullet,mhealth,bhealth,winner):
    canvas.blit(bg,(0,0))
    for i in mbullet:
        canvas.blit(ring_img,(i.x,i.y))
    # for i in bbullet:
    #      canvas.blit(shell_img,(i.x,i.y))
    canvas.blit(bowser,(shell.x, shell.y))
    canvas.blit(mario,(ring.x, ring.y))

    pygame.draw.rect(canvas,"black",border)
    if gamestate == "start":
        canvas.blit(font2.render("Mario vs Bowser Game", True, "red"), (W/3, H/3))
        canvas.blit(font1.render("Arrow keys + Ctrl to move/shoot Mario", True, "red"), (W/5, H/2))
        canvas.blit(font1.render("Press Ctrl to start", True, "red"), (W/3, H/2 + 50))

    elif gamestate == "play":
        
        canvas.blit(mario, (ring.x, ring.y))
        canvas.blit(bowser, (shell.x, shell.y))
        for b in mbullet:
            canvas.blit(ring_img, (b.x, b.y))
        for b in bbullet:
            canvas.blit(shell_img, (b.x, b.y))

        canvas.blit(font1.render(f"Mario Health: {mhealth}", True, "white"), (40, 40))
        canvas.blit(font1.render(f"Bowser Health: {bhealth}", True, "white"), (W - 250, 40))

    elif gamestate == "end":
        canvas.blit(font1.render(f"Winner: {winner}", True, "yellow"), (W/2 - 150, H/2))


def handleplayers(keypressed,ring,shell):
    if keypressed[pygame.K_RIGHT] and shell.x+shell.width<W:
        shell.x+=10
    if keypressed[pygame.K_LEFT] and shell.x>border.x+border.width:
        shell.x-=10
    if keypressed[pygame.K_UP] and shell.y>0:
        shell.y-=10    
    if keypressed[pygame.K_DOWN] and shell.y+ shell.height<H:
        shell.y+=10
    if keypressed[pygame.K_d] and ring.x + ring.width < border.x:
        ring.x+=10
    if keypressed[pygame.K_a] and ring.x>0:
        ring.x-=10
    if keypressed[pygame.K_w] and ring.y>0:
       ring.y-=10
    if keypressed[pygame.K_s] and ring.y+ ring.height<H:
        ring.y+=10
    
    if random.randint(1,100)<5:
        x=random.randint(-100,100)
        y=random.randint(-100,100)
        if x<0 and shell.x>=x*(-1):
            shell.x+=x
        if x>0 and shell.x<=border.x-shell.width-x:
            shell.x+=x
        if y<0 and shell.y>=y*(-1):
            shell.y+=y
        if y>0 and shell.y<=H-shell.height-y:
            shell.y+=y

def handle_bullets(ring,shell,mbullet,bbullet):
    #print(len(ybullet))
    for i in mbullet:
        i.x+=10
        print(i.x)
        if i.x>W:
            mbullet.remove(i)
        if i.colliderect(shell):
            print("green got hit")
            pygame.event.post(pygame.event.Event(bhit))
            mbullet.remove(i)
            continue
        for r in bbullet:
            if i.colliderect(r):
                bbullet.remove(r)
                mbullet.remove(i)
                break
        
            
    for i in bbullet:
        if i.colliderect(ring):
            bbullet.remove(i)
            print("blue got hit")

        i.x-=10
        if i.x<0:
            bbullet.remove(i)

def main():
    shell=pygame.Rect(W-200,H/2,mw,mh)
    ring=pygame.Rect(100,H/2,bw,bh)
    mbullet,bbullet=[],[]
    mhealth=10
    bhealth=10
    winner=None
    global gamestate
    while 1:
        #print(len(mbullet))
        display(ring,shell,mbullet,bbullet,mhealth,bhealth,winner)
        for i in pygame.event.get():
            if i.type==pygame.QUIT:
                pygame.quit()
            if i.type==pygame.KEYDOWN:
                if i.key==pygame.K_LCTRL and len(mbullet)<=10:
                     if gamestate=="play":
                        b=pygame.Rect(ring.x,ring.y+ring.height/2,20,8)
                        mbullet.append(b)
                if i.key==pygame.K_SPACE and gamestate!="play":
                        gamestate="play"
                        winner=None
                        mhealth=10
                        bhealth=10
                        mbullet=[]
                        bbullet=[]
            if i.type==mhit:
                mhealth-=1
            if i.type==bhit:
                bhealth-=1
        if mhealth==0:
            winner="bowser"
        if bhealth==0:
            winner="mario"
        if winner:
            gamestate="end"

        if gamestate=="play":
            #print("hello")
            # if random.randint(1,50) <3:
            #     b=pygame.Rect(ring.x,ring.y+ring.height/2,20,8)
            #     mbullet.append(b)
            #print(mbullet)
            if random.randint(1, 100) < 3:
                g=pygame.Rect(shell.x, shell.y + shell.height / 2, 20, 8)
                bbullet.append(g)
            keypressed=pygame.key.get_pressed()
            handleplayers(keypressed,ring,shell)
            handle_bullets(ring,shell,mbullet,bbullet)

        pygame.display.update()
main()