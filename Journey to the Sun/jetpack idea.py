elif event.key == pygame.K_w:
                    jump = 1 
                    grav = grav * -2
                    if jump == 1 and jump_check == 1:
                        grav = grav * -2
                        pygame.time.delay(50)
                        grav = 3                        
                        yCoord -= 101
                        jump = 0
                        jump_check = 0

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    xSpeed = 0
                elif event.key == pygame.K_w:
                    ySpeed = 0
                    grav = 3
