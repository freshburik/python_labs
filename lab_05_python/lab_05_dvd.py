import pygame 

clock = pygame.time.Clock()

x = 500
y = 250

pygame.init()
screen = pygame.display.set_mode((x, y))
pygame.display.set_caption("dvd")


DVD = pygame.image.load("images/dvd.png").convert_alpha()
DVD_x = 0
DVD_y = 0

speed = 3

k_x = 1
k_y = 1


running = True
clock = pygame.time.Clock()


while running:    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((255, 255, 255))
    
    screen.blit(DVD, (DVD_x, DVD_y))
    
    DVD_x += k_x * speed
    DVD_y += k_y * speed

    if DVD_x >= (x - 61)  or DVD_x <= 0:
        k_x *= -1
    if DVD_y >= (y - 21) or DVD_y <= 0:
        k_y *= -1

    
    pygame.display.update()
    clock.tick(60)
pygame.quit()
