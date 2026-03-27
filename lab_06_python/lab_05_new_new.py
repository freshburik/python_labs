import pygame 

clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((1131, 551))
pygame.display.set_caption("fight")

sea = pygame.image.load("images/sea.jpg").convert_alpha()
sea_x = 0
sea_y = 0

ship = pygame.image.load("images/ship.png").convert_alpha()
ship_x = -200
ship_y = 250

smoke_1 = pygame.image.load("images/smoke.png").convert_alpha()
smoke_1_x = -250
smoke_1_y = 200

bg_ship = pygame.image.load("images/Big_ship.png").convert_alpha()
b_ship_x = 1130
b_ship_y = 190

smoke_2 = pygame.image.load("images/smoke.png").convert_alpha()
smoke_2_x = 1130
smoke_2_y = 190

kalmar = [pygame.image.load("images/kalmar_1.png").convert_alpha(), pygame.image.load("images/kalmar_2.png").convert_alpha()]
kalmar[0] = pygame.transform.smoothscale(kalmar[0], (kalmar[0].get_width() / 2, kalmar[0].get_height() / 2))
kalmar[1] = pygame.transform.smoothscale(kalmar[1], (kalmar[1].get_width() / 2, kalmar[1].get_height() / 2))
kalmar_x = 1200
kalmar_y = 500

periud = 0
running = True

angle = 0
speed = 0
count = 0
speed_k = 0
clock = pygame.time.Clock()


while running:    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.blit(sea, (sea_x, sea_y))
    screen.blit(bg_ship, (b_ship_x, b_ship_y))
    screen.blit(ship, (ship_x, ship_y))
    
    if (kalmar_x < -400):
        kalmar_x = 1200

    if (b_ship_x < -500):
        b_ship_x = 1200
    speed_k -= 1

    if (periud == 0):
        if (ship_x != 300):
            speed += 1
            ship_x += 1
            smoke_1_x += 1
            
            b_ship_x -= 1
            smoke_2_x -= 1

            if (speed > 60 and speed < 120): 
                sea_y += 0.25

                b_ship_y -= 0.3
                ship_y += 0.3
            elif (speed > 0 and speed < 60):
                sea_y -= 0.25

                b_ship_y += 0.3
                ship_y -= 0.3
            elif (speed > 120):
                speed = 0

        else:
            periud += 1
            speed = 0
    elif (periud == 1):
        if (count != 3):
            speed += 1

            b_ship_x -= 0.1
            smoke_2_x -= 0.1
            ship_x += 0.1
            smoke_1_x += 0.1

            if (speed > 60 and speed < 120): 
                screen.blit(smoke_2, (smoke_2_x, smoke_2_y))
                
                sea_y += 0.25
                b_ship_y -= 0
                smoke_2_y -= 0.3
                
                ship_y += 0.3
                smoke_1_y += 0.3

                
            elif (speed > 0 and speed < 60):
                
                screen.blit(smoke_1, (smoke_1_x, smoke_1_y))
                sea_y -= 0.25

                b_ship_y += 0
                smoke_2_y += 0.3
                
                ship_y -= 0.3
                smoke_1_y -= 0.3

            elif (speed > 120):
                speed = 0
                count += 1
            
        else:
            periud += 1
            speed = 0
    
    elif (periud == 2):
        if (sea_y > -400):
            sea_y -= 1

            

            b_ship_x -= 1
            b_ship_y -= 1

            kalmar_y -= 1

            speed_k -= 1
            
            if (speed_k <= 120 and speed_k > 20):
                screen.blit(kalmar[0], (kalmar_x, kalmar_y))
                kalmar_x -= (speed_k / 10 )
            elif (speed_k < 21 and speed_k >= 0):
                screen.blit(kalmar[1], (kalmar_x, kalmar_y))
                kalmar_x -= (speed_k / 10 )
            else:
                speed_k = 120


            speed += 1

            if speed % 50 == 0:
                angle -= 1  
                ship_y -= 15
                ship = pygame.transform.rotate(ship, angle)
                object_rect = ship.get_rect(center=[ship_x, ship_y])
            
            if (speed > 60 and speed < 120):                 
                b_ship_y -= 0.2
                
            elif (speed > 0 and speed < 60):
                b_ship_y += 0.2

            elif (speed > 120):
                speed = 0
        else:
            periud += 1
    elif (periud == 3):
        b_ship_x -= 1

        speed_k -= 1
            
        if (speed_k <= 120 and speed_k > 20):
            screen.blit(kalmar[0], (kalmar_x, kalmar_y))
            kalmar_x -= (speed_k / 10 )
        elif (speed_k < 21 and speed_k >= 0):
            screen.blit(kalmar[1], (kalmar_x, kalmar_y))
            kalmar_x -= (speed_k / 10 )
        else:
            speed_k = 120

    pygame.display.flip()


    clock.tick(60)
pygame.quit()
