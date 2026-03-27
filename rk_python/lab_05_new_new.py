import pygame
import math
import sys

# --- Инициализация Pygame ---
pygame.init()
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Вращающиеся (спирали)")
clock = pygame.time.Clock()

# --- Параметры спирали ---
a = 60
k = 0.15
phi_max = 2* math.pi
angle_step = 0.05

# Центры спиралей
center1 = (WIDTH // 2, HEIGHT // 2 - 130)
center2 = (WIDTH // 2, HEIGHT // 2 + 90)  # сдвинем ближе для касания

# Углы вращения
rotation1 = 0
rotation2 = math.pi + 59.8  # инвертируем фазу нижней спирали (развёрнута "в лицо" верхней)

# Получение точек спирали и замыкающей линии
def get_spiral_shape(center, direction, rotation_angle):
    points = []
    phi = 0
    while phi <= phi_max:
        r = a * math.exp(k * phi)
        angle = phi * direction + rotation_angle
        x = r * math.cos(angle) + center[0]
        y = r * math.sin(angle) + center[1]
        points.append((x, y))
        phi += angle_step

    if len(points) >= 2:
        points.append(points[0])
    return points

# --- Главный цикл ---
running = True
while running:
    clock.tick(60)
    screen.fill((10, 10, 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Обновляем углы вращения
    rotation1 += 0.03
    rotation2 -= 0.03

    # Получаем формы спиралей
    spiral1 = get_spiral_shape(center1, direction=-1, rotation_angle=rotation1)
    spiral2 = get_spiral_shape(center2, direction=-1, rotation_angle=rotation2)

    # Рисуем
    pygame.draw.lines(screen, (255, 100, 100), False, spiral1, 2)
    pygame.draw.lines(screen, (100, 200, 255), False, spiral2, 2)

    pygame.display.flip()

pygame.quit()
sys.exit()