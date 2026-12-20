WIDTH = 640     # SCREEN WIDTH
HEIGHT = 640    # SCREEN HEIGHT
GRID_SIZE = 32  # BACKGROUND GRID SIZE

CHUNK_SIZE = WIDTH // 8  # SIZE OF EACH CHUNK (FOR CACHING GRASS BLADES)

# Grass Settings
GRASS_PROPERTIES = {
    "color" : (63, 155, 11),
    "size"  : [8, 64],
    "pivot" : (4, 64),  # Relative to the size (centered-bottom)
}
