import pygame 

pygame.init()
screen = pygame.display.set_mode((250, 500))
pygame.display.set_caption("dvd")

# Загрузка изображения
DVD = pygame.image.load("images/dvd.png").convert_alpha()

# Начальные позиции
DVD_x = 0
DVD_y = 0

# Скорость и направление
speed = 3
k_x = 1  # 1 - вправо, -1 - влево
k_y = 1  # 1 - вниз, -1 - вверх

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
    
    
    if DVD_x >= 439 or DVD_x <= 0:
        k_x *= -1
    if DVD_y >= 479 or DVD_y <= 0:
        k_y *= -1
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()