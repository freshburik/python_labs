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

plane_very_far = pygame.image.load("images/plane_very_far.png").convert_alpha()
plane_very_far_x = 1200
plane_very_far_y = 50

plane_close = pygame.image.load("images/plane_close.png").convert_alpha()
plane_close_x = 650
plane_close_y = -200

city = pygame.image.load("images/backgroung.png").convert_alpha()
city_x = -1692
city_y = -1400

airport = pygame.image.load("images/airoport_3.png").convert_alpha()
airport_x = -120
airport_y = 700

periud = 0
speed = 0

running = True
clock = pygame.time.Clock()


while running:    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.blit(city, (city_x, city_y))
    
    screen.blit(airport, (airport_x, airport_y))
    screen.blit(moon, (moon_x, moon_y))

    screen.blit(plane_close, (plane_close_x, plane_close_y)) 
    screen.blit(plane_very_far, (plane_very_far_x, plane_very_far_y))

    screen.blit(entry, (entry_x, entry_y))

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

            plane_very_far_x -= 3.5 * speed
            plane_very_far_y += 0.75

            city_x += 1
            city_y -= 0.25

            speed += 0.005
        else:            
            periud += 1
    elif periud == 3:
        periud += 1
    elif periud == 4:
        if airport_y > 100:
            airport_y -= 2

            moon_x += 0.5
            moon_y -= 1

            city_y -= 1         
            city_x += 0.1  

            plane_close_y += 0.3
            plane_close_x -= 0.5
            
        elif (plane_close_x > 340):
            plane_close_x -= 1
            plane_close_y += 2.75

            city_x += 0.1

        else:    
            periud += 1

    clock.tick(120)
pygame.quit()
