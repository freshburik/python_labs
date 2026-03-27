import pygame 

clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((959, 700))
pygame.display.set_caption("landing")

moon = pygame.image.load("images/moon.png").convert_alpha()
moon_x = -100
moon_y = 200

entry = pygame.image.load("images/entry.png").convert_alpha()
entry_x = 0
entry_y = 0

signal_1 = pygame.image.load("images/signals.png").convert_alpha()
signal_1_x = 1296
signal_1_y = 63

signal_2 = pygame.image.load("images/signals.png").convert_alpha()
signal_2_x = 1231
signal_2_y = 83

signal_time = 0

plane_very_far = pygame.image.load("images/plane_very_far.png").convert_alpha()
plane_very_far_x = 1200
plane_very_far_y = 50

plane_front = pygame.image.load("images/plane_front.png").convert_alpha()
plane_front_x = -100
plane_front_y = -200

plane_back = pygame.image.load("images/plane_back.png").convert_alpha()
plane_back_x = -100
plane_back_y = -195

plane_left_wing = pygame.image.load("images/plane_left_wing.png").convert_alpha()
plane_left_wing_x = -100
plane_left_wing_y = -190

plane_right_wing = pygame.image.load("images/plane_right_wing.png").convert_alpha()
plane_right_wing_x = -100
plane_right_wing_y = -190

city = pygame.image.load("images/backgroung.png").convert_alpha()
city_x = -1692
city_y = -1400

airport = pygame.image.load("images/airoport_3.png").convert_alpha()
airport_x = -120
airport_y = 700

periud = 0
running = True

speed = 0

clock = pygame.time.Clock()


while running:    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    screen.blit(city, (city_x, city_y))
    
    screen.blit(airport, (airport_x, airport_y))
    
    screen.blit(moon, (moon_x, moon_y))

    screen.blit(plane_very_far, (plane_very_far_x, plane_very_far_y))

    screen.blit(plane_left_wing, (plane_left_wing_x, plane_left_wing_y)) 
    screen.blit(plane_back, (plane_back_x, plane_back_y)) 
    if signal_time >= 2 and signal_time <= 2.3:
        screen.blit(signal_1, (signal_2_x, signal_2_y))


    screen.blit(plane_front, (plane_front_x, plane_front_y)) 
    if signal_time >= 2.7 and signal_time <= 3:
        screen.blit(signal_1, (signal_1_x, signal_1_y))
    screen.blit(plane_right_wing, (plane_right_wing_x, plane_right_wing_y)) 

    

    screen.blit(entry, (entry_x, entry_y))

    
    
    if signal_time > 3:
        signal_time = 0
    signal_time += 0.05

    if city_x == 0:
        city_x = -1692

    pygame.display.flip()


    if periud == 0:
        if (speed < 1):
            speed += 0.01

        elif (entry_x < 1000):
            entry_x += speed * 1
            entry_y -= 2
            speed += 0.05
        else:
            periud += 1
            speed = 1
    elif periud == 1:        
        if city_y < -900:
            city_y += 2
            city_x -= 1
        else:
            periud += 1
    elif periud == 2:
        if (plane_very_far_x > -150):

            moon_x += 0.5
            moon_y -= 0.125

            signal_1_x -= 3.5 * speed
            signal_2_x -= 3.5 * speed

            signal_1_y += 0.75
            signal_2_y += 0.75

            plane_very_far_x -= 3.5 * speed
            plane_very_far_y += 0.75

            city_x += 1
            city_y -= 0.25

            speed += 0.005
        else:            
            periud += 1
    elif periud == 3:
        periud += 1

        signal_1_x = 226
        signal_1_y = -40

        signal_2_x = 43
        signal_2_y = -84
    elif periud == 4:
        
        if airport_y > 100:
            airport_y -= 2

            moon_x += 0.5
            moon_y -= 1

            city_y -= 1         
            city_x += 0.1  

            plane_front_y += 0.3
            signal_1_y += 0.3
            plane_back_y += 0.3
            signal_2_y += 0.3
            plane_right_wing_y += 0.3
            plane_left_wing_y += 0.3

            plane_front_x += 0.5
            signal_1_x += 0.5
            plane_back_x += 0.5
            signal_2_x += 0.5
            plane_right_wing_x += 0.5
            plane_left_wing_x += 0.5
            
        elif (plane_front_x < 205):
            plane_front_x += 1
            signal_1_x += 1
            plane_back_x += 1.55
            signal_2_x += 1.55
            plane_right_wing_x += 1.15
            plane_left_wing_x += 1.65
            
            plane_front_y += 2.8
            signal_1_y += 2.8
            plane_back_y += 2.77
            signal_2_y += 2.77
            plane_right_wing_y += 2.73
            plane_left_wing_y += 2.73

            city_x += 0.1

        else:    
            print(plane_back_x, plane_back_y)
            print(signal_1_x, signal_1_y)
            print(signal_2_x, signal_2_y)
            periud += 1

    clock.tick(60)
pygame.quit()
