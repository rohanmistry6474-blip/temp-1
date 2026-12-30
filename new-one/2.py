import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Camera Clamping - Looser Margin")
clock = pygame.time.Clock()

# Square map size (in pixels) and tile grid
MAP_SIZE = 1200
TILE_SIZE = 100
MARGIN = 250  # Larger value = more background space around the edges
BG_COLOR = (25, 28, 36)
GRID_COLOR = (65, 75, 95)
BORDER_COLOR = (230, 140, 40)

# Camera represents the top-left corner of the viewport in world (map) coordinates
cam_x, cam_y = 0, 0
dragging = False
last_mouse = (0, 0)


def clamp_camera(x, y, view_w, view_h, map_w, map_h, margin=MARGIN):
    min_x = -margin
    min_y = -margin
    max_x = max(min_x, map_w - view_w + margin)
    max_y = max(min_y, map_h - view_h + margin)

    # If the viewport is wider/taller than the map plus margins, center it
    if view_w > map_w + margin * 2:
        x = (map_w - view_w) / 2
    else:
        x = max(min_x, min(x, max_x))

    if view_h > map_h + margin * 2:
        y = (map_h - view_h) / 2
    else:
        y = max(min_y, min(y, max_y))

    return x, y


running = True
while running:
    view_w, view_h = screen.get_size()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            dragging = True
            last_mouse = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            dragging = False
        elif event.type == pygame.MOUSEMOTION and dragging:
            mx, my = event.pos
            dx = mx - last_mouse[0]
            dy = my - last_mouse[1]
            last_mouse = (mx, my)

            cam_x -= dx
            cam_y -= dy
            cam_x, cam_y = clamp_camera(cam_x, cam_y, view_w, view_h, MAP_SIZE, MAP_SIZE)

    screen.fill(BG_COLOR)

    # Draw the square map offset by the camera
    for row in range(0, MAP_SIZE, TILE_SIZE):
        for col in range(0, MAP_SIZE, TILE_SIZE):
            rect = pygame.Rect(col - cam_x, row - cam_y, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, GRID_COLOR, rect, width=2)

    map_rect = pygame.Rect(-cam_x, -cam_y, MAP_SIZE, MAP_SIZE)
    pygame.draw.rect(screen, BORDER_COLOR, map_rect, width=4)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()