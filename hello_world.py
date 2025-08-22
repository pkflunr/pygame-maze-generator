import pygame
import randomized_prims as prims


# enum for indices so i can declare vector2s as 2-tuples
X = 0
Y = 1

TILE_SIZE = 16
COMPONENT_SIZE = 3 # number of tiles wide and long a maze component is, must be >=3
COMPONENT_DIMENSIONS = (30, 15) # number of components wide and tall the entire maze is
SCREEN_WIDTH = TILE_SIZE * COMPONENT_SIZE * COMPONENT_DIMENSIONS[X]
SCREEN_HEIGHT = TILE_SIZE * COMPONENT_SIZE * COMPONENT_DIMENSIONS[Y]


# pygame setup
pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

wall_sprite = pygame.image.load("website_brick.png")


#get level data
def generate_level():
    level_data = [[False for i in range(COMPONENT_DIMENSIONS[Y] * COMPONENT_SIZE)] for j in range(COMPONENT_DIMENSIONS[X] * COMPONENT_SIZE)]
    prims_data = prims.randomized_prims(COMPONENT_DIMENSIONS[X], COMPONENT_DIMENSIONS[Y])

    # generate each component
    for component_x in range(COMPONENT_DIMENSIONS[X]):
        for component_y in range(COMPONENT_DIMENSIONS[Y]):
            # calculate the bounds of the component
            top, left, bottom, right = component_y * COMPONENT_SIZE, component_x * COMPONENT_SIZE, component_y * COMPONENT_SIZE + COMPONENT_SIZE - 1, component_x * COMPONENT_SIZE + COMPONENT_SIZE - 1
            # for each component, the corners are always solid, the center is always passable, and the sides depend on prims data
            # fill in the corners
            level_data[left][top] = True
            level_data[right][top] = True
            level_data[left][bottom] = True
            level_data[right][bottom] = True
            # and then for each of the component's sides, fill them if the prims data does not signal a connection
            if prims.bit_unflagged(prims_data[component_x][component_y], prims.UP):
                for i in range(left + 1, right):
                    level_data[i][top] = True
            if prims.bit_unflagged(prims_data[component_x][component_y], prims.DOWN):
                for i in range(left + 1, right):
                    level_data[i][bottom] = True
            if prims.bit_unflagged(prims_data[component_x][component_y], prims.LEFT):
                for i in range(top + 1, bottom):
                    level_data[left][i] = True
            if prims.bit_unflagged(prims_data[component_x][component_y], prims.RIGHT):
                for i in range(top + 1, bottom):
                    level_data[right][i] = True
    
    return level_data

mydata = generate_level()
print(mydata)

def draw_maze(data):
    rect = wall_sprite.get_rect()
    for i in range(int(SCREEN_WIDTH / TILE_SIZE)):
        for j in range(int(SCREEN_HEIGHT / TILE_SIZE)):
            if data[i][j]:
                screen.blit(wall_sprite, rect.move(i * TILE_SIZE, j * TILE_SIZE))



## Main game loop
while running:
    # termination handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #drawing calls
    screen.fill("gray")

    draw_maze(mydata)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
