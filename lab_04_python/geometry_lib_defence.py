from typing import List, Tuple
import math

def point_in_circle(point, circle):
    x, y = point
    cx, cy, r = circle
    
    distance = math.sqrt((x - cx) ** 2 + (y - cy) ** 2)
    
    return (distance <= r)

def find_circle_with_most_inside(circles):
    max_count = -1
    result_circle = None
    
    for i, current_circle in enumerate(circles):
        count = 0
        cx1, cy1, r1 = current_circle
        
        for j, other_circle in enumerate(circles):
            if (i == j):
                continue
                
            cx2, cy2, r2 = other_circle
            if (math.sqrt((cx2 - cx1) ** 2 + (cy2 - cy1) ** 2) + r2) <= r1:
                count += 1
                
        if (count > max_count):
            max_count = count
            result_circle = current_circle
    

    if (max_count > 0):
        return (result_circle, max_count)  
    else:
        return (None, 0)