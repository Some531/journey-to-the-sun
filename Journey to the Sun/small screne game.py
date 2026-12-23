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

size = (1500,840)
screen = pygame.display.set_mode(size)
 
pygame.display.set_caption("Journey to the Sun")

#Fonts
font = pygame.font.SysFont('Calibri', 25, True, False)
midfont = pygame.font.SysFont('Calibri', 50, True, False)
bigfont = pygame.font.SysFont('Calibri', 210, True, False)

clock = pygame.time.Clock()

#Sprites

spacedog = pygame.image.load("space_dog.png")
dog = pygame.transform.scale(spacedog, (75,100))
mid_dog = pygame.transform.scale(spacedog, (150,200))
big_dog = pygame.transform.scale(spacedog, (430,600))
space = pygame.image.load("space.jpg")
moonIMG = pygame.image.load("moon.png")
moon = pygame.transform.scale(moonIMG,(300,300))
venusIMG = pygame.image.load("venus.png")
venus = pygame.transform.scale(venusIMG,(300,300))
earthIMG = pygame.image.load("earth.png")
earth = pygame.transform.scale(earthIMG,(3500,500))
rockIMG = pygame.image.load("rock.png")
rock = pygame.transform.scale(rockIMG,(100,100))
sunIMG = pygame.image.load("sun.png")
sun = pygame.transform.scale(sunIMG,(1000,575))
spacekeyIMG = pygame.image.load("space key.png")
s_key = pygame.transform.scale(spacekeyIMG,(25,25))
levels = pygame.image.load("level select.jpg")
lock = pygame.image.load("lock.jpg")
need_key = pygame.image.load("need_key.jpg")
tickIMG = pygame.image.load("tick.png")
tick = pygame.transform.scale(tickIMG,(200,200))
speechbubbleIMG = pygame.image.load("speechbubble.png")
speechbubble = pygame.transform.scale(speechbubbleIMG,(250,250))
space_satellite = pygame.image.load("space satellite.png")
v_satellite = pygame.transform.scale(space_satellite,(150,400))
h_satellite = pygame.transform.rotate(v_satellite,270)
buttonIMG = pygame.image.load("button.png")
button = pygame.transform.scale(buttonIMG, (40,40))
pressed_buttonIMG = pygame.image.load("pressed button.png")
pressed_button = pygame.transform.scale(pressed_buttonIMG, (40,40))
s_gemIMG = pygame.image.load("space_gem.png")
s_gem = pygame.transform.scale(s_gemIMG,(25,25))

keyinv = []

def gameMenu():

    #Global menuSelect must be stated at the beginning of each function,
    #each function needs to be told that the global variable is being used
    #if global is not stated the function will use its own instance of menuSelect
    
    global menuSelect
    
    menu = True

    while menu:
        pygame.display.set_caption("Journey to the Sun: Menu")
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
                    menuSelect = 4
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    if playRect.collidepoint(pos):
                        menu = False
                        menuSelect = 1
                    if secret_sun.collidepoint(pos):
                        if "rocket" in keyinv:
                            menu = False
                            menuSelect = 7
                        else:
                            menu = False
                            menuSelect = 5                            
                    if speeder.collidepoint(pos):
                        if "speed" in keyinv:
                            keyinv.remove("speed")
                        else:
                            keyinv.append("speed")
                    
                    
        screen.blit(space, (0,0))
        secret_sun = pygame.draw.ellipse(screen, WHITE,[675,37,450,450])
        screen.blit(sun,(400,-25))
        screen.blit(mid_dog,(380,280))
        speeder = pygame.Rect(880,660,80,30)

    
        #Game menu rectangles
        playRect = pygame.draw.rect(screen, BLACK,[270,550,430,210])
        playrect = pygame.draw.rect(screen, WHITE,[270,550,430,210],(3))
        black_text = pygame.draw.rect(screen, BLACK,[750,550,500,206])
        black_text2 = pygame.draw.rect(screen, BLACK,[400,125,220,100])


        #Game menu text
        play = bigfont.render("PLAY", True, WHITE)
        text1 = font.render("Press the M key to go back to this menu", True, WHITE)
        text2 = font.render("                Press the Q key to quit", True, WHITE)
        text3 = font.render("Press the A and D keys to move left and right", True, WHITE)
        text4 = font.render("                Press the W key to jump", True, WHITE)
        text5 = midfont.render("Journey", True, WHITE)
        text6 = midfont.render("to the Sun", True, WHITE)
             
        # --- Go ahead and update the screen with what we've drawn.
        screen.blit(play, [270, 560])
        screen.blit(text1, [800, 560])
        screen.blit(text2, [800, 610])
        screen.blit(text3, [778, 660])
        screen.blit(text4, [793, 710])
        screen.blit(text5, [400,130])
        screen.blit(text6, [400,180])
                
        pygame.display.flip()
 
        # --- Limit to 60 frames per second
        clock.tick(60)

def level_select():

    global menuSelect

    screen.blit(space, (0,0))
    screen.blit(big_dog, (10,200))
    screen.blit(speechbubble, (150,10))
    go_menu_rect = pygame.Rect(430,10,200,50)
    pygame.draw.rect(screen, BLACK,[445,25,200,50])
    pygame.draw.rect(screen, WHITE,[430,10,200,50],(3))
    go_menu = font.render("BACK TO MENU", True, WHITE)
    screen.blit(go_menu,[445,25])
    pygame.draw.rect(screen, BLACK,[620,130,300,50])
    pygame.draw.rect(screen, WHITE,[620,130,300,50],(3))
    lvl_select = font.render("Level Selection", True, WHITE)
    screen.blit(lvl_select,[700,143])

    u_need_key = 0

    level = True

    while level:
        pygame.display.set_caption("Journey to the Sun: Level Selection")        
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

        moon_select_rect = pygame.Rect(525,312,204,203)
        venus_select_rect = pygame.Rect(821,311,204,203)
        mercury_select_rect = pygame.Rect(527,570,204,203)
        sun_select_rect = pygame.Rect(821,570,204,203)

        if u_need_key == 0:
            if "inner_key" in keyinv:
                screen.blit(levels,(470,250))
                screen.blit(tick,(525,312))
                screen.blit(tick,(821,311))
                screen.blit(tick,(527,600))
                screen.blit(tick,(821,600))
            elif "mercury_key" in keyinv:
                screen.blit(levels,(470,250))
                screen.blit(tick,(525,312))
                screen.blit(tick,(821,311))
                screen.blit(tick,(107,600))
            elif "venus_key" in keyinv:
                screen.blit(levels,(470,250))
                screen.blit(tick,(525,312))
                screen.blit(tick,(821,311))
                screen.blit(lock,(827,580))
            elif "moon_key" in keyinv:
                screen.blit(levels,(470,250))
                screen.blit(tick,(525,312))
                screen.blit(lock,(533,578))
                screen.blit(lock,(827,580))
            else:
                screen.blit(levels,(470,250))
                screen.blit(lock,(825,315))
                screen.blit(lock,(533,578))
                screen.blit(lock,(827,580))            
                
        elif u_need_key == 1:
            screen.blit(need_key,(660,275))
            need_key_close = pygame.Rect(835,277,23,23)
            if need_key_close.collidepoint(pos):
                u_need_key = 2
        elif u_need_key == 2:
            del need_key_close
            u_need_key = 0
        else:
            pass

        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def e_moon():

    global menuSelect

    rock_rect_1 = pygame.Rect(240,700,30,1)
    rock_rect_2 = pygame.Rect(390,600,30,1)
    rock_rect_3 = pygame.Rect(540,520,30,1)
    rock_rect_4 = pygame.Rect(690,440,30,1)
    rock_rect_5 = pygame.Rect(840,360,30,1)
    rock_rect_6 = pygame.Rect(990,280,30,1)
    rock_rect_7 = pygame.Rect(1140,200,30,1)
    rock_rect_8 = pygame.Rect(1390,540,30,1)

    key_display_toggle1 = 0

    moon_key = False

    gravtoggle = False

    grav = 3

    jump = 0

    jump_check = 0

    jump_timer = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    
    playGame1 = True
        
    while playGame1:
        pygame.display.set_caption("Journey to the Sun: Earth to Moon")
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
                    if "speed" in keyinv:
                        xSpeed = -6
                    else:
                        xSpeed = -3                     
                elif event.key == pygame.K_d:
                    if "speed" in keyinv:
                        xSpeed = 6
                    else:
                        xSpeed = 3                    
                elif event.key == pygame.K_w:                    
                    jump = 1

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                
                            
        if xCoord >1423:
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
        elif dogRect.colliderect(rock_rect_8):
            yCoord = rock_rect_8.top - 99
            jump_check = 1
        else:
            yCoord += grav
            
        xCoord += xSpeed
        yCoord += ySpeed

        if gravtoggle == False:
            grav = 3
        elif gravtoggle == True:
            grav = -1.5

        if jump == 1 and jump_check == 1:
            gravtoggle = True
            yCoord -=4
            if jump_timer==0:
                jump_timer = 601
            elif jump_timer > 1:
                jump_timer-=30
            elif jump_timer == 1:
                gravtoggle = False
                jump = 0
                jump_check = 0
                jump_timer = 0
            else:
                pass

        if key_display_toggle1 == 0:
            screen.blit(s_key,(1385,515))
            key_Rect1 = pygame.Rect(1385,515,25,25)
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
            moonRect1 = pygame.Rect(1250,-180,300,300)
            if dogRect.colliderect(moonRect1):
                keyinv.append("moon_key")
                playGame1 = False
                menuSelect = 1    
        else:
            pass
        
        dogRect = pygame.Rect(xCoord,yCoord,75,100)        
        screen.blit(moon,(1250,-180)) 
        screen.blit(earth,(-1000,815))
        rock_1 = screen.blit(rock,(200,700))
        rock_2 = screen.blit(rock,(350,600))
        rock_3 = screen.blit(rock,(500,520))
        rock_4 = screen.blit(rock,(650,440))
        rock_5 = screen.blit(rock,(800,360))
        rock_6 = screen.blit(rock,(950,280))
        rock_7 = screen.blit(rock,(1100,200))
        rock_8 = screen.blit(rock,(1350,540))

        screen.blit(dog,(xCoord,yCoord))        
        screen.blit(keyText, [50,50])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def m_venus(): 
    global menuSelect

    rock_rect_1 = pygame.Rect(200,580,30,1)
    rock_rect_2 = pygame.Rect(55,480,30,1)
    rock_rect_3 = pygame.Rect(200,360,30,1)
    rock_rect_4 = pygame.Rect(595,312,30,1)
    rock_rect_5 = pygame.Rect(595,572,30,1)
    rock_rect_6 = pygame.Rect(440,440,30,1)
    rock_rect_7 = pygame.Rect(825,440,30,1)
    rock_rect_8 = pygame.Rect(1300,572,30,1)
    rock_rect_9 = pygame.Rect(960,280,30,1)
    rock_rect_10 = pygame.Rect(1150,352,30,1)
    rock_rect_11 = pygame.Rect(1450,300,30,1)
    rock_rect_12 = pygame.Rect(440,440,30,1)
    
    vertical_satellite_rect = pygame.Rect(270,320,50,350)    

    key_display_toggle2 = 0

    venus_key = False

    venus_button = 0

    gravtoggle = False
    
    grav = 3

    jump = 0

    jump_check = 0

    jump_timer = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    moonRect2 = pygame.Rect(-50,700,300,300)

    h_sat_position = 0
    
    playGame2 = True

    while playGame2:
        pygame.display.set_caption("Journey to the Sun: Moon to Venus")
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
                    if "speed" in keyinv:
                        xSpeed = -6
                    else:
                        xSpeed = -3                     
                elif event.key == pygame.K_d:
                    if "speed" in keyinv:
                        xSpeed = 6
                    else:
                        xSpeed = 3                    
                elif event.key == pygame.K_w:                    
                    jump = 1
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
                    
        if xCoord >1423:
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
        elif dogRect.colliderect(rock_rect_10):
            yCoord = rock_rect_10.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_11):
            yCoord = rock_rect_11.top - 99
            jump_check = 1
        elif dogRect.colliderect(rock_rect_12):
            yCoord = rock_rect_12.top - 99
            jump_check = 1

              
        else:
            yCoord += grav
        rock_8 = screen.blit(rock,(1260,572))

        if venus_button == 0:
            button_rect = pygame.Rect(1292,545,40,40)
            screen.blit(button,(1292,545))
            if dogRect.colliderect(button_rect):
                venus_button = 1
                h_sat_position = 1
        elif venus_button == 1:
            screen.blit(pressed_button,(1292,545))            
        else:
            pass

        if dogRect.colliderect(vertical_satellite_rect):
            if dogRect.right >=270 and dogRect.right <=275:
                xCoord = 195
            if dogRect.left >=317 and dogRect.left <=320:
                xCoord = 320
            if dogRect.bottom >=320 and dogRect.bottom <=325:
                yCoord = vertical_satellite_rect.top - 99
                jump_check = 1
        if h_sat_position == 0:
            screen.blit(h_satellite,(1100,62))
            horizontal_satellite_rect = pygame.Rect(1150,112,350,50)
            if dogRect.colliderect(horizontal_satellite_rect):
                if dogRect.right >=1150 and dogRect.right <=1155:
                    xCoord = 1075
                if dogRect.bottom >=112 and dogRect.bottom <=117:
                    yCoord = horizontal_satellite_rect.top - 99
                    jump_check = 1
                if dogRect.top <=162 and dogRect.top >=157:
                    yCoord = 162                    
        elif h_sat_position == 1:
            screen.blit(h_satellite,(950,62))
            horizontal_satellite_rect = pygame.Rect(1000,112,350,50)
            if dogRect.colliderect(horizontal_satellite_rect):
                if dogRect.right >=1000 and dogRect.right <=1005:
                    xCoord = 925
                if dogRect.left >=1347 and dogRect.left <=1350:
                    xCoord = 1350
                if dogRect.bottom >=112 and dogRect.bottom <=117:
                    yCoord = horizontal_satellite_rect.top - 99
                    jump_check = 1
                if dogRect.top <=162 and dogRect.top >=157:
                    yCoord = 162             
        else:
            pass    

        xCoord += xSpeed
        yCoord += ySpeed

        if gravtoggle == False:
            grav = 3
        elif gravtoggle == True:
            grav = -1.5

        if jump == 1 and jump_check == 1:
            gravtoggle = True
            yCoord -=4
            if jump_timer==0:
                jump_timer = 601
            elif jump_timer > 1:
                jump_timer-=30
            elif jump_timer == 1:
                gravtoggle = False
                jump = 0
                jump_check = 0
                jump_timer = 0
            else:
                pass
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
            venus_rect = pygame.Rect(1300,-180,300,300)
            if dogRect.colliderect(venus_rect):
                keyinv.append("venus_key")                
                playGame2 = False
                menuSelect = 1 
                
        dogRect = pygame.Rect(xCoord,yCoord,75,100)
        screen.blit(moon,(-50,700))
        rock_1 = screen.blit(rock,(160,580))
        rock_2 = screen.blit(rock,(15,480))
        rock_3 = screen.blit(rock,(160,360))        
        rock_4 = screen.blit(rock,(555,312))
        rock_5 = screen.blit(rock,(555,572))
        rock_6 = screen.blit(rock,(400,440))
        rock_7 = screen.blit(rock,(785,440))
        rock_9 = screen.blit(rock,(920,280))
        rock_10 = screen.blit(rock,(1110,352))
        rock_11 = screen.blit(rock,(1410,300))
        rock_12 = screen.blit(rock,(400,440))
        screen.blit(v_satellite,(220,300))
        screen.blit(venus,(1300,-180))
        screen.blit(dog,(xCoord,yCoord))

        screen.blit(keyText, [50,50])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def v_mercury():
    global menuSelect

    key_display_toggle3 = 0

    mercury_key = False

    mercury_rect = screen.blit(s_key,(0,0))
    
    grav = 3

    gravtoggle = False

    jump = 0

    jump_check = 0

    jump_timer = 0

    space_gem_toggle_1 = 0
    space_gem_toggle_2 = 0
    space_gem_toggle_3 = 0
    space_gem_toggle_4 = 0
    space_gem_toggle_5 = 0
    space_gem_toggle_6 = 0
    space_gem_toggle_7 = 0
    space_gem_toggle_8 = 0
    space_gem_toggle_9 = 0
    space_gem_toggle_10 = 0

    gems = 0    
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    
    playGame3 = True

    while playGame3:        
        pygame.display.set_caption("Journey to the Sun: Venus to Mercury")
        pygame.display.flip()
        screen.blit(space, (0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    playGame3 = False
                    menu = True
                    menuSelect = 0
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()                    
                if event.key == pygame.K_a:
                    if "speed" in keyinv:
                        xSpeed = -6
                    else:
                        xSpeed = -3                     
                elif event.key == pygame.K_d:
                    if "speed" in keyinv:
                        xSpeed = 6
                    else:
                        xSpeed = 3                    
                elif event.key == pygame.K_w:                    
                    jump = 1                                      
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
        if xCoord >1423:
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

        if gravtoggle == False:
            grav = 3
        elif gravtoggle == True:
            grav = -1.5

        if jump == 1 and jump_check == 1:
            gravtoggle = True
            yCoord -=4
            if jump_timer==0:
                jump_timer = 601
            elif jump_timer > 1:
                jump_timer-=30
            elif jump_timer == 1:
                gravtoggle = False
                jump = 0
                jump_check = 0
                jump_timer = 0
            else:
                pass
            
        if space_gem_toggle_1 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect1 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect1):
                space_gem_toggle_1 = 1
                gems +=1                
        elif space_gem_toggle_1 == 1:
            del gem_Rect1
            space_gem_toggle_1 = 2
        else:
            pass
        
        if space_gem_toggle_2 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect2 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect2):
                space_gem_toggle_2 = 1
                gems +=1                
        elif space_gem_toggle_2 == 1:
            del gem_Rect2
            space_gem_toggle_2 = 2
        else:
            pass
        
        if space_gem_toggle_3 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect3 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect3):
                space_gem_toggle_3 = 1
                gems +=1                
        elif space_gem_toggle_3 == 1:
            del gem_Rect3
            space_gem_toggle_3 = 2
        else:
            pass
        
        if space_gem_toggle_4 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect4 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect4):
                space_gem_toggle_4 = 1
                gems +=1                
        elif space_gem_toggle_4 == 1:
            del gem_Rect4
            space_gem_toggle_4 = 2
        else:
            pass

        if space_gem_toggle_5 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect5 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect5):
                space_gem_toggle_5 = 1
                gems +=1                
        elif space_gem_toggle_5 == 1:
            del gem_Rect5
            space_gem_toggle_5 = 2
        else:
            pass
        
        if space_gem_toggle_6 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect6 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect6):
                space_gem_toggle_6 = 1
                gems +=1                
        elif space_gem_toggle_6 == 1:
            del gem_Rect6
            space_gem_toggle_6 = 2
        else:
            pass

        if space_gem_toggle_7 == 0:
            screen.blit(s_gem,(280,605))
            gem_Rect7 = pygame.Rect(280,605,25,25)
            if dogRect.colliderect(gem_Rect7):
                space_gem_toggle_7 = 1
                gems +=1                
        elif space_gem_toggle_7 == 1:
            del gem_Rect7
            space_gem_toggle_7 = 2
        else:
            pass

        if space_gem_toggle_8 == 0:
            screen.blit(s_gem,(80,605))
            gem_Rect8 = pygame.Rect(80,605,25,25)
            if dogRect.colliderect(gem_Rect8):
                space_gem_toggle_8 = 1
                gems +=1                
        elif space_gem_toggle_8 == 1:
            del gem_Rect8
            space_gem_toggle_8 = 2
        else:
            pass

        if space_gem_toggle_9 == 0:
            screen.blit(s_gem,(580,605))
            gem_Rect9 = pygame.Rect(580,605,25,25)
            if dogRect.colliderect(gem_Rect9):
                space_gem_toggle_9 = 1
                gems +=1                
        elif space_gem_toggle_9 == 1:
            del gem_Rect9
            space_gem_toggle_9 = 2
        else:
            pass

        if space_gem_toggle_10 == 0:
            screen.blit(s_gem,(480,605))
            gem_Rect10 = pygame.Rect(480,605,25,25)
            if dogRect.colliderect(gem_Rect3):
                space_gem_toggle_10 = 1
                gems +=1                
        elif space_gem_toggle_10 == 1:
            del gem_Rect10
            space_gem_toggle_10 = 2
        else:
            pass

        if gems >= 10:
            key_display_toggle3 = 1


        if key_display_toggle3 == 1:
            screen.blit(s_key,(600,605))
            key_Rect3 = pygame.Rect(600,605,25,25)
            if dogRect.colliderect(key_Rect3):
                key_display_toggle3 = 2
                mercury_key = True                
        elif key_display_toggle3 == 2:
            del key_Rect3
            key_display_toggle3 = 0
        else:
            pass

        keyText = font.render("Key: ", True, WHITE)
        gemText = font.render("Gems: " + str(gems), True, WHITE)

        if mercury_key == True:
            keyText = font.render("Key: Acquired", True, WHITE)
            mercury_rect = pygame.Rect(400,-180,300,300)
            if dogRect.colliderect(mercury_rect):
                keyinv.append("mercury_key")                
                playGame2 = False
                menuSelect = 1
        
        dogRect = pygame.Rect(xCoord,yCoord,75,100)
        screen.blit(dog,(xCoord,yCoord))
        screen.blit(keyText, [50,50])
        screen.blit(gemText, [50,75])
        
        pygame.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def m_sun():
    
    global menuSelect

    key_display_toggle4 = 0

    sun_key = False
    
    grav = 3
    
    gravtoggle = False

    jump = 0

    jump_check = 0

    jump_timer = 0
    
    xSpeed = 0
    ySpeed = 0

    xCoord = 10
    yCoord = 720

    dogRect = pygame.Rect(xCoord,yCoord,75,100)
    
    playGame4 = True

    while playGame4:
        pygame.display.set_caption("Journey to the Sun: Mercury to the Sun")        
        pygame.display.flip()
        screen.blit(space, (0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    playGame4 = False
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
        if xCoord >1423:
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

        if gravtoggle == False:
            grav = 3
        elif gravtoggle == True:
            grav = -1.5

        if jump == 1 and jump_check == 1:
            gravtoggle = True
            yCoord -=4
            if jump_timer==0:
                jump_timer = 601
            elif jump_timer > 1:
                jump_timer-=30
            elif jump_timer == 1:
                gravtoggle = False
                jump = 0
                jump_check = 0
                jump_timer = 0
            else:
                pass         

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
        screen.blit(v_satellite,(400,20))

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


