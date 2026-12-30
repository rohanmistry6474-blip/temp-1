import pygame

class Camera:
    def __init__(self):
        self.tile_size = 180
        self.x_offset = 10
        self.y_offset = 10
        
        self.grid_colour = ("blue")
        self.is_dragging = False
        self.drag_moved =  False
        
        self.last_mouse_pos = (0,0)  #smooth draggin'
        self.selected_tile = None
        
        self.zoom = 1.0
        self.max_zoom = 1.5
        self.min_zoom = 0.20
        self.zoom_scale = 1.2
        
    def tile_selector(self, position, board_width, board_height):
        mouse_x, mouse_y = position
        if self.tile_size <=0:
            return None
        
        column = int((mouse_x - self.x_offset) // self.tile_size)
        row = int((mouse_y - self.y_offset) // self.tile_size)
        
        if not (0 <= row < board_height and 0 <= column < board_width):
            return None
        
        clicked_tile = (row,column)
        
        if self.selected_tile == clicked_tile:
            self.selected_tile = None
        else:
            self.selected_tile = clicked_tile
        return self.selected_tile
        
    def draw_tile_selector(self, screen):
        if self.selected_tile is not None:
            
            row,column = self.selected_tile
            x_coordinate = int(self.x_offset + column * self.tile_size)
            y_coordinate = int(self.y_offset + row * self.tile_size)
            rect = pygame.Rect(x_coordinate, y_coordinate, self.tile_size,self.tile_size)
            pygame.draw.rect(screen,("yellow"), rect, 3)
        
        
    def handle_event(self,event, board_width, board_height):
            surface = pygame.display.get_surface()
            if surface:
                center_x, center_y = surface.get_rect().center
            else:
                center_x, center_y = (0,0)
                
            center_tile_x = (center_x - self.x_offset) / self.tile_size    
            center_tile_y = (center_y - self.y_offset) / self.tile_size    
            
            
            if event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_a:
                    self.zoom = min(self.max_zoom, self.zoom * self.zoom_scale)
                    self.tile_size = int(180 * self.zoom)
                    self.x_offset = center_x - center_tile_x * self.tile_size
                    self.y_offset = center_y - center_tile_y * self.tile_size
            
            
                 elif event.key == pygame.K_l:
                    self.zoom = max(self.min_zoom, self.zoom / self.zoom_scale)
                    self.tile_size = int(180 * self.zoom)
                    self.x_offset = center_x - center_tile_x * self.tile_size
                    self.y_offset = center_y - center_tile_y * self.tile_size
                    
                 elif event.key == pygame.K_r:
                    self.zoom = 1.0
                    self.tile_size = int(180 * self.zoom)
                    self.x_offset = center_x - center_tile_x * self.tile_size
                    self.y_offset = center_y - center_tile_y * self.tile_size
                    
            
            
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.is_dragging = True
                self.drag_moved = False
                self.last_mouse_pos = event.pos
                
                
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                was_dragging = self.is_dragging
                self.is_dragging = False
                
                if (
                    was_dragging
                    and not self.drag_moved
                    and board_width is not None
                    and board_height is not None
                ):
                    self.tile_selector(event.pos, board_width, board_height)
                
                
                
            elif event.type == pygame.MOUSEMOTION and self.is_dragging == True:
                
                new_virt_pos_x, new_virt_pos_y = event.pos
                last_virt_x, last_virt_y = self.last_mouse_pos
                
                changed_x = (new_virt_pos_x - last_virt_x) * 0.85
                changed_y = (new_virt_pos_y - last_virt_y) * 0.85
                
                if abs(new_virt_pos_x - last_virt_x) > 3 or abs(new_virt_pos_y - last_virt_y) > 3:
                    self.drag_moved = True
        
                
                self.x_offset +=  changed_x
                self.y_offset +=  changed_y
                
                self.last_mouse_pos = (new_virt_pos_x, new_virt_pos_y)

