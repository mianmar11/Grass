WIDTH = 640     # SCREEN WIDTH
HEIGHT = 640    # SCREEN HEIGHT
GRID_SIZE = 32  # BACKGROUND GRID SIZE

CHUNK_SIZE = 80 # SIZE OF EACH CHUNK (FOR CACHING GRASS BLADES)
NEIGHBOR_CHUNK_OFFSETS = [ # Draw from topright to bottomleft
    (4, -4), (3, -4), (2, -4), (1, -4), (0, -4), (-1, -4), (-2, -4), (-3, -4), (-4, -4), 
    (4, -3), (3, -3), (2, -3), (1, -3), (0, -3), (-1, -3), (-2, -3), (-3, -3), (-4, -3), 
    (4, -2), (3, -2), (2, -2), (1, -2), (0, -2), (-1, -2), (-2, -2), (-3, -2), (-4, -2), 
    (4, -1), (3, -1), (2, -1), (1, -1), (0, -1), (-1, -1), (-2, -1), (-3, -1), (-4, -1), 
    (4, 0),  (3, 0),  (2, 0),  (1, 0),  (0, 0),  (-1, 0),  (-2, 0),  (-3, 0),  (-4, 0), 
    (4, 1),  (3, 1),  (2, 1),  (1, 1),  (0, 1),  (-1, 1),  (-2, 1),  (-3, 1),  (-4, 1), 
    (4, 2),  (3, 2),  (2, 2),  (1, 2),  (0, 2),  (-1, 2),  (-2, 2),  (-3, 2),  (-4, 2), 
    (4, 3),  (3, 3),  (2, 3),  (1, 3),  (0, 3),  (-1, 3),  (-2, 3),  (-3, 3),  (-4, 3), 
    (4, 4),  (3, 4),  (2, 4),  (1, 4),  (0, 4),  (-1, 4),  (-2, 4),  (-3, 4),  (-4, 4), 
    (4, 5),  (3, 5),  (2, 5),  (1, 5),  (0, 5),  (-1, 5),  (-2, 5),  (-3, 5),  (-4, 5), 
] # Note: (May need to add more offsets to columns if the blade rotation causes baldes to be drawn outside of the chunk they are in)


# Grass Settings
MAX_PUSH = 60        # Maximum angle that a blade of grass can be pushed by a force (in degrees)
MAX_ANGLE = 80       # Maximum angle that a blade of grass can be rotated by any circumstance (in degrees)
GRASS_PROPERTIES = {
    "color" : (63, 155, 11),# RGB Color of the Grass Blade
    "size"  : [8, 64],      # Width and Height of the Grass Blade Image
    "pivot" : (4, 64),      # Relative to the size (centered-bottom)
    "collision_radius" : 24,# Radius of the collision circle for each Grass Blade (Centered at the center poistion)
}
