
#This code shows a working menu using key presses and mouse clicks.
#Each menu option/function requires it's own game loop. The game menu
#option currently run is determined via that main game loop and a variable
#called menuSelect.

import pygame
import time

# Define some colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0,0,255)
AQUA = (0, 255, 255)
 
pygame.init()
 
# Set the width and height of the screen [width, height]

size = (700,850)
screen = pygame.display.set_mode(size)
 
pygame.display.set_caption("Journey to the Sun")

#Fonts
font = pygame.font.SysFont('Calibri', 25, True, False)

clock = pygame.time.Clock()

#Sprites

spacedog = pygame.image.load("space_dog.png")
dog = pygame.transform.scale(spacedog, (75,100))
space = pygame.image.load("space.jpg")
moonIMG = pygame.image.load("moon.png")
moon = pygame.transform.scale(moonIMG,(300,300))
earthIMG = pygame.image.load("earth.png")
earth = pygame.transform.scale(earthIMG,(1500,500))
rockIMG = pygame.image.load("rock.png")
rock = pygame.transform.scale(rockIMG,(100,100))
title = pygame.image.load("title.jpg")
spacekeyIMG = pygame.image.load("space key.png")
s_key = pygame.transform.scale(spacekeyIMG,(25,25))
levels = pygame.image.load("level select.jpg")
lock = pygame.image.load("lock.jpg")
need_key = pygame.image.load("need_key.jpg")
tickIMG = pygame.image.load("tick.png")
tick = pygame.transform.scale(tickIMG,(200,200))
space_satellite = pygame.image.load("space satellite.png")
satellite = pygame.transform.scale(space_satellite,(300,500))

keyinv = []

def gameMenu():

    #Global menuSelect must be stated at the beginning of each function,
    #each function needs to be told that the global variable is being used
    #if global is not stated the function will use its own instance of menuSelect
    
    global menuSelect
    
    menu = True

    while menu:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    menu = False
                    menuSelect = 1
                    #print(menuSelect)
                if event.key == pygame.K_2:
                    menu = False
                    menuSelect = 2
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    if playRect.collidepoint(pos):
                        menu = False
                        menuSelect = 1                    
                    if infoRect.collidepoint(pos):
                        menu = False
                        menuSelect = 4
                    if secret_sun.collidepoint(pos):
                        if "inner_key" in keyinv:
                            menu = False
                            menuSelect = 7
                        else:
                            print("Ouch! The Sun is hot!")
                    
                    

        screen.blit(space, (0,0))
        screen.blit(title,(0,50))
        screen.blit(dog,(100,280))
    
        #Game menu rectangles
        playRect = pygame.draw.rect(screen, BLACK,[180,452,130,35])
        infoRect = pygame.draw.rect(screen, BLACK,[330,452,180,35])
        playrect = pygame.draw.rect(screen, WHITE,[180,452,130,35],(3))
        inforect = pygame.draw.rect(screen, WHITE,[330,452,180,35],(3))        
        black_text = pygame.draw.rect(screen, BLACK,[90,500,500,206])
        secret_sun = pygame.Rect(235,105,300,300)        

        #Game menu text
        play = font.render("1. Play", True, WHITE)
        info = font.render("2. Information", True, WHITE)
        text1 = font.render("Press the m key to go back to this menu", True, WHITE)
        text2 = font.render("                Press the Q key to quit.", True, WHITE)
        text3 = font.render("Press the A and D keys to move left and right", True, WHITE)
        text4 = font.render("                Press the W key to jump", True, WHITE)
     
        # --- Go ahead and update the screen with what we've drawn.
        screen.blit(play, [200, 460])
        screen.blit(info, [350, 460])
        screen.blit(text1, [130, 510])
        screen.blit(text2, [130, 560])
        screen.blit(text3, [112, 610])
        screen.blit(text4, [130, 660])
        
        pygame.display.flip()
 
        # --- Limit to 60 frames per second
        clock.tick(60)

def level_select():

    global menuSelect

    screen.blit(space, (0,0))
    screen.blit(levels,(50,250))
    go_menu_rect = pygame.Rect(10,10,200,50)
    pygame.draw.rect(screen, BLACK,[25,25,200,50])
    pygame.draw.rect(screen, WHITE,[10,10,200,50],(3))
    go_menu = font.render("BACK TO MENU", True, WHITE)
    screen.blit(go_menu,[25,25])
    pygame.draw.rect(screen, BLACK,[200,130,300,50])
    pygame.draw.rect(screen, WHITE,[200,130,300,50],(3))
    lvl_select = font.render("Level Selection", True, WHITE)
    screen.blit(lvl_select,[280,143])

    u_need_key = 0

    level = True

    while level:
        pygame.display.flip
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    level = False
                    menu = True
                    menuSelect = 0
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    if go_menu_rect.collidepoint(pos):
                        level = False
                        menuSelect = 0                    
                    if moon_select_rect.collidepoint(pos):
                        level = False
                        menuSelect = 3
                    if venus_select_rect.collidepoint(pos):
                        if "moon_key" in keyinv:
                            level = False
                            menuSelect = 4
                        else:
                            u_need_key = 1                                                        
                            
                    if mercury_select_rect.collidepoint(pos):
                        if "venus_key" in keyinv:
                            level = False
                            menuSelect = 5
                        else:
                            u_need_key = 1 
                    if sun_select_rect.collidepoint(pos):
                        if "mercury_key" in keyinv:
                            level = False
                            menuSelect = 6
                        else:
                            u_need_key = 1 

        moon_select_rect = pygame.Rect(105,312,204,203)
        venus_select_rect = pygame.Rect(401,311,204,203)
        mercury_select_rect = pygame.Rect(107,570,204,203)
        sun_select_rect = pygame.Rect(401,570,204,203)

        if u_need_key == 0:
            if "moon_key" in keyinv:
                screen.blit(levels,(50,250))
                screen.blit(tick,(105,312))
                screen.blit(lock,(113,578))
                screen.blit(lock,(407,580))
            elif "venus_key" in keyinv:
                screen.blit(levels,(50,250))
                screen.blit(tick,(105,312))
                screen.blit(tick,(401,311))
                screen.blit(lock,(407,580))
            elif "mercury_key" in keyinv:
                screen.blit(levels,(50,250))
                screen.blit(tick,(105,312))
                screen.blit(tick,(401,311))
                screen.blit(tick,(107,600))
            elif "inner_key" in keyinv:
                screen.blit(levels,(50,250))
                screen.blit(tick,(105,312))
                screen.blit(tick,(401,311))
                screen.blit(tick,(107,600))
                screen.blit(tick,(401,600))                
            else:
                screen.blit(levels,(50,250))
                screen.blit(lock,(405,315))
                screen.blit(lock,(113,578))
                screen.blit(lock,(407,580))            
                
        elif u_need_key == 1:
            need_key_close = pygame.Rect(415,277,23,23)
            if need_key_close.collidepoint(pos):
                u_need_key = 2
        elif u_need_key == 2:
            del need_key_close
            u_need_key = 0
        else:
            pass
        if u_need_key == 1:
            screen.blit(need_key,(240,275))
        

        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def e_moon():

    global menuSelect

    rock_rect_1 = pygame.Rect(240,700,30,1)
    rock_rect_2 = pygame.Rect(390,600,30,1)
    rock_rect_3 = pygame.Rect(540,500,30,1)
    rock_rect_4 = pygame.Rect(390,350,30,1)
    rock_rect_5 = pygame.Rect(240,250,30,1)
    rock_rect_6 = pygame.Rect(90,500,30,1)
    rock_rect_7 = pygame.Rect(390,100,30,1)

    key_display_toggle1 = 0

    moon_key = False
    
    grav = 3

    jump = 0

    jump_check = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    
    playGame1 = True
        
    while playGame1:
        pygame.display.flip()
        screen.blit(space, (0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    playGame1 = False
                    menu = True
                    menuSelect = 0
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()                    
                if event.key == pygame.K_a:
                    xSpeed = -3                    
                elif event.key == pygame.K_d:
                    xSpeed = 3                    
                elif event.key == pygame.K_w:                    
                    jump = 1

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
        
        if xCoord >623:
            xSpeed = 0
            xCoord -=1
        elif xCoord <=0:
            xSpeed = 0
            xCoord +=1
        elif yCoord >720:
            ySpeed = 0
            jump_check = 1
        elif yCoord <=0:
            ySpeed = 0
            yCoord +=1
        elif dogRect.colliderect(rock_rect_1):
            yCoord = rock_rect_1.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_2):
            yCoord = rock_rect_2.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_3):
            yCoord = rock_rect_3.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_4):
            yCoord = rock_rect_4.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_5):
            yCoord = rock_rect_5.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_6):
            yCoord = rock_rect_6.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_7):
            yCoord = rock_rect_7.top - 99
            jump_check = 1
        else:
            yCoord += grav

        xCoord += xSpeed
        yCoord += ySpeed

        if jump == 1 and jump_check == 1:
            yCoord -=101
            jump = 0
            jump_check = 0
            
                               
        if key_display_toggle1 == 0:
            screen.blit(s_key,(80,475))
            key_Rect1 = pygame.Rect(80,475,25,25)
            if dogRect.colliderect(key_Rect1):
                key_display_toggle1 = 1
                moon_key = True
        elif key_display_toggle1 == 1:
            del key_Rect1
            key_display_toggle1 = 2
        else:
            pass


        keyText = font.render("Key: ", True, WHITE)
        
        if moon_key == True:
            keyText = font.render("Key: Acquired", True, WHITE)
            moonRect1 = pygame.Rect(400,-180,300,300)
            if dogRect.colliderect(moonRect1):
                keyinv.append("moon_key")
                playGame1 = False
                menuSelect = 1    
        else:
            pass
        
        dogRect = pygame.Rect(xCoord,yCoord,75,100)        
        screen.blit(moon,(400,-180)) 
        screen.blit(earth,(-400,815))
        screen.blit(dog,(xCoord,yCoord))
        rock_1 = screen.blit(rock,(200,700))
        rock_2 = screen.blit(rock,(350,600))
        rock_3 = screen.blit(rock,(500,500))
        rock_4 = screen.blit(rock,(350,350))
        rock_5 = screen.blit(rock,(200,250))
        rock_6 = screen.blit(rock,(50,500))
        rock_7 = screen.blit(rock,(350,100))       
        
        screen.blit(keyText, [50,50])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def m_venus(): 
    global menuSelect

    rock_rect_1 = pygame.Rect(200,580,30,1)
    rock_rect_2 = pygame.Rect(45,500,30,1)
    rock_rect_3 = pygame.Rect(200,360,30,1)
    rock_rect_4 = pygame.Rect(45,280,30,1)
    rock_rect_5 = pygame.Rect(200,190,30,1)
    rock_rect_6 = pygame.Rect(340,100,30,1)
    rock_rect_7 = pygame.Rect(500,352,30,1)
    rock_rect_8 = pygame.Rect(595,572,30,1)
    rock_rect_9 = pygame.Rect(440,520,30,1)
    

    key_display_toggle2 = 0

    venus_key = False
    
    grav = 3

    jump = 0

    jump_check = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 700

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    moonRect2 = pygame.Rect(-50,700,300,300)
    
    playGame2 = True

    while playGame2:
        pygame.display.flip()
        screen.blit(space, (0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    playGame2 = False
                    menu = True
                    menuSelect = 0
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()                    
                if event.key == pygame.K_a:
                    xSpeed = -3                    
                elif event.key == pygame.K_d:
                    xSpeed = 3                    
                elif event.key == pygame.K_w:
                    jump = 1                                        
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
                    
        if xCoord >623:
            xSpeed = 0
            xCoord -=1
        elif xCoord <=0:
            xSpeed = 0
            xCoord +=1
        elif yCoord > 720:
            ySpeed = 0
            jump_check = 1
        elif yCoord <=0:
            ySpeed = 0
            yCoord +=1
        elif dogRect.colliderect(moonRect2):
            yCoord = moonRect2.top -99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_1):
            yCoord = rock_rect_1.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_2):
            yCoord = rock_rect_2.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_3):
            yCoord = rock_rect_3.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_4):
            yCoord = rock_rect_4.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_5):
            yCoord = rock_rect_5.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_6):
            yCoord = rock_rect_6.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_7):
            yCoord = rock_rect_7.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_8):
            yCoord = rock_rect_8.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_9):
            yCoord = rock_rect_9.top - 99
            jump_check = 1
        else:
            yCoord += grav

        xCoord += xSpeed
        yCoord += ySpeed

        if jump == 1 and jump_check == 1:
            yCoord -=100          
            jump = 0
            jump_check = 0        
                   
        if key_display_toggle2 == 0:
            screen.blit(s_key,(600,550))
            key_Rect2 = pygame.Rect(600,550,25,25)
            if dogRect.colliderect(key_Rect2):
                key_display_toggle2 = 1
                venus_key = True
        elif key_display_toggle2 == 1:
            del key_Rect2
            key_display_toggle2 = 2
        else:
            pass


        keyText = font.render("Key: ", True, WHITE)

        if venus_key == True:
            keyText = font.render("Key: Acquired", True, WHITE)
            venus_rect = pygame.Rect(400,-180,300,300)
            if dogRect.colliderect(venus_rect):
                keyinv.append("venus_key")                
                playGame2 = False
                menuSelect = 1 
                
        dogRect = pygame.Rect(xCoord,yCoord,75,100)        
        screen.blit(dog,(xCoord,yCoord))
        screen.blit(moon,(-50,700))
        rock_1 = screen.blit(rock,(160,580))
        rock_2 = screen.blit(rock,(25,500))
        rock_3 = screen.blit(rock,(160,360))
        rock_4 = screen.blit(rock,(15,280))
        rock_5 = screen.blit(rock,(160,190))
        rock_6 = screen.blit(rock,(300,100))
        rock_7 = screen.blit(rock,(500,352))
        rock_8 = screen.blit(rock,(555,572))
        rock_9 = screen.blit(rock,(400,520))
        
        screen.blit(keyText, [50,50])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)
        
     

def v_mercury():
    global menuSelect

    key_display_toggle3 = 0

    mercury_key = False
    
    grav = 3

    jump = 0

    jump_check = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    
    playGame3 = True

    while playGame3:
        
        pygame.display.flip()
        screen.blit(space, (0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    playGame1 = False
                    menu = True
                    menuSelect = 0
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()                    
                if event.key == pygame.K_a:
                    xSpeed = -3                    
                elif event.key == pygame.K_d:
                    xSpeed = 3                    
                elif event.key == pygame.K_w:
                    jump = 1                                        
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
        if xCoord >623:
            xSpeed = 0
            xCoord -=1
        elif xCoord <=0:
            xSpeed = 0
            xCoord +=1
        elif yCoord >720:
            ySpeed = 0
            jump_check = 1
        elif yCoord <=0:
            ySpeed = 0
            yCoord +=1
        else:
            yCoord += grav

        xCoord += xSpeed
        yCoord += ySpeed

        if jump == 1 and jump_check == 1:
            yCoord -=101          
            jump = 0
            jump_check = 0        
                   


        if key_display_toggle3 == 0:
            key_Rect3 = pygame.Rect(80,475,25,25)
            if dogRect.colliderect(key_Rect3):
                key_display_toggle3 = 1
                mercury_key = True
                
        elif key_display_toggle3 == 1:
            del key_Rect3
            key_display_toggle3 = 2
        else:
            pass


        keyText = font.render("Key: ", True, WHITE)
        

        
        dogRect = pygame.Rect(xCoord,yCoord,75,100)        
        screen.blit(dog,(xCoord,yCoord))
        if key_display_toggle3 == 0:
            screen.blit(s_key,(80,475))            
        else:
            pass
        
        screen.blit(keyText, [50,50])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)
        
    

def m_sun():
    
    global menuSelect

    key_display_toggle4 = 0

    sun_key = False
    
    grav = 3

    jump = 0

    jump_check = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    
    playGame4 = True

    while playGame4:
        pygame.display.flip()
        screen.blit(space, (0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    playGame2 = False
                    menu = True
                    menuSelect = 0
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()                    
                if event.key == pygame.K_a:
                    xSpeed = -3                    
                elif event.key == pygame.K_d:
                    xSpeed = 3                    
                elif event.key == pygame.K_w:
                    jump = 1                                        
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
        if xCoord >623:
            xSpeed = 0
            xCoord -=1
        elif xCoord <=0:
            xSpeed = 0
            xCoord +=1
        elif yCoord >720:
            ySpeed = 0
            jump_check = 1
        elif yCoord <=0:
            ySpeed = 0
            yCoord +=1
        else:
            yCoord += grav

        xCoord += xSpeed
        yCoord += ySpeed

        if jump == 1 and jump_check == 1:
            yCoord -=101          
            jump = 0
            jump_check = 0        
                   


        if key_display_toggle4 == 0:
            key_Rect4 = pygame.Rect(80,475,25,25)
            if dogRect.colliderect(key_Rect4):
                key_display_toggle4 = 1
                sun_key = True
        elif key_display_toggle4 == 1:
            del key_Rect4
            key_display_toggle4 = 2
        else:
            pass


        keyText = font.render("Key: ", True, WHITE)
                
        dogRect = pygame.Rect(xCoord,yCoord,75,100)        
        screen.blit(dog,(xCoord,yCoord))
        if key_display_toggle4 == 0:
            screen.blit(s_key,(80,475))            
        else:
            pass
        
        screen.blit(keyText, [50,50])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)
        
    
def inner_sun():
    print("last level")
    

        
    

def information():

    global menuSelect

    info = True

    while info:
        
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_m:
                        info = False
                        menu = True
                        menuSelect = 0
                    if event.key == pygame.K_q:
                        pygame.quit()
                        quit()
        screen.fill(BLACK)
        
        pygame.draw.rect(screen, GREEN, [220,100,250,100],0)
        screen.blit(need_key,(240,400))
        screen.blit(tick,(30,30))
        screen.blit(satellite,(400,20))

        pygame.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

gameMenu()
while True:

    print(menuSelect)
    
    if menuSelect == 0:
        gameMenu()
    elif menuSelect == 1:
        level_select()
    elif menuSelect == 2:
        information()
    elif menuSelect == 3:
        e_moon()
    elif menuSelect == 4:
        m_venus()
    elif menuSelect == 5:
        v_mercury()
    elif menuSelect == 6:
        m_sun()
    elif menuSelect == 7:
        inner_sun()
    
    
