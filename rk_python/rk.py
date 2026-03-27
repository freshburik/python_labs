# РК по python Соколов Сергей ИУ7-22Б

import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

WHITE = (255, 255, 255)
BLUE = (66,170,255)
BLACK = (0, 0, 0)

amplitude = 25
frequency = 0.02
phase = 0

helicopter_x = 0
helicopter_speed = 0.5
helicopter_angle = 0
propeller_angle = 0
propeller_speed = 10

helicopter_length = 40
helicopter_height = 20
mast_height = 40



mast_width = 3
propeller_length = 30
propeller_width = 4

clock = pygame.time.Clock()
running = True

wave_points = []
for x in range(WIDTH):
    y = HEIGHT // 2 + amplitude * math.sin(frequency * x + phase)
    wave_points.append((x, y))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill(BLUE)
    
    if len(wave_points) > 1:
        pygame.draw.lines(screen, WHITE, False, wave_points, 2)
    
    helicopter_x += helicopter_speed
    if helicopter_x > WIDTH:
        helicopter_x = -helicopter_length
    
    helicopter_y = HEIGHT // 2 + amplitude * math.sin(frequency * helicopter_x + phase)


    wave_derivative = amplitude * frequency * math.cos(frequency * helicopter_x + phase)
    helicopter_angle_rad = math.atan(wave_derivative)
    
    propeller_angle += propeller_speed
    
    surface_width = helicopter_length + mast_height + 10
    surface_height = max(helicopter_height * 2 + mast_height + 10, mast_height + 10)
    
    helicopter_surface=pygame.Surface((surface_width,surface_height),pygame.SRCALPHA)
    
    support_x_in_surface = mast_height // 2 + helicopter_length / 2
    support_y_in_surface = helicopter_height * 3 // 2 + mast_height // 2
    
    support_point_in_surface_coords = (support_x_in_surface, support_y_in_surface)
    
    triangle_height = helicopter_height
    half_base = helicopter_length / 2

    triangle_points_relative = [(0,0), (-half_base,-triangle_height), (half_base,-triangle_height)]

    triangle_points_absolute = [(support_point_in_surface_coords[0] + point[0], support_point_in_surface_coords[1] + point[1]) for point in triangle_points_relative]

    pygame.draw.polygon(helicopter_surface, BLACK, triangle_points_absolute)

    pygame.draw.rect(helicopter_surface, BLACK, (support_point_in_surface_coords[0] - mast_width / 2, support_point_in_surface_coords[1] - mast_height, mast_width, mast_height))

    propeller_center_x = support_point_in_surface_coords[0]
    propeller_center_y = support_point_in_surface_coords[1] - mast_height

    propeller_surface = pygame.Surface((propeller_length * 2, propeller_length * 2),pygame.SRCALPHA)

    prop_center = (propeller_length, propeller_length)

    for i in range(4):
        angle = propeller_angle + i * 90
        rad_angle= math.radians(angle)

        end_x = prop_center[0] + math.cos(rad_angle) * propeller_length
        end_y = prop_center[1] + math.sin(rad_angle) * propeller_length

        pygame.draw.line(propeller_surface, BLACK, prop_center, (end_x,end_y), propeller_width)

    rotated_propeller=pygame.transform.rotate(propeller_surface,-math.degrees(helicopter_angle_rad))

    
    prop_rect = rotated_propeller.get_rect()
    prop_rect.center = (propeller_center_x,propeller_center_y)
    
    helicopter_surface.blit(rotated_propeller, prop_rect)

    rotated_helicopter = pygame.transform.rotate(helicopter_surface, -math.degrees(helicopter_angle_rad))
    
    rect_rotated_helicopter = rotated_helicopter.get_rect()
    rect_rotated_helicopter.center = (helicopter_x, helicopter_y)
    
 
    
    screen.blit(rotated_helicopter, rect_rotated_helicopter)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()