import pygame
import randomized_prims as prims
import random

# enum for indices so i can declare vector2s as 2-tuples
X = 0
Y = 1

TILE_SIZE = 16
COMPONENT_SIZE = 3 # number of tiles wide and long a maze component is, must be >=3
COMPONENT_DIMENSIONS = (30, 15) # number of components wide and tall the entire maze is
BOTTOM_BAR_SIZE = 2 * TILE_SIZE # number of pixels tall the options bar at the bottom of the screen is
SCREEN_WIDTH = TILE_SIZE * COMPONENT_SIZE * COMPONENT_DIMENSIONS[X]
MAZE_HEIGHT = TILE_SIZE * COMPONENT_SIZE * COMPONENT_DIMENSIONS[Y]
SCREEN_HEIGHT = MAZE_HEIGHT + BOTTOM_BAR_SIZE

BUTTON_WIDTH = 205
BUTTON_HEIGHT = 28

KEY_REPEAT_DELAY_MS = 500

# pygame setup
pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

pygame.key.set_repeat(KEY_REPEAT_DELAY_MS)

wall_sprite = pygame.image.load("website_brick.png")
player_sprite = pygame.image.load("stick_figure.png")

button_rect = pygame.Rect(SCREEN_WIDTH / 2 - BUTTON_WIDTH / 2, MAZE_HEIGHT + (BOTTOM_BAR_SIZE - BUTTON_HEIGHT) / 2, BUTTON_WIDTH, BUTTON_HEIGHT)
button_already_pressed = False


pygame.key.set_repeat()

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

# randomize player starting position
player_pos = (0, 0)
while mydata[player_pos[X]][player_pos[Y]]:
    player_pos = (random.randrange(len(mydata)), random.randrange(len(mydata[0])))

def player_input():
    global player_pos
    is_input_pressed = pygame.key.get_pressed()
    input_direction = (0, 0)
    if is_input_pressed[pygame.K_a]:
        input_direction = (input_direction[X] - 1,input_direction[Y])
    if is_input_pressed[pygame.K_w]:
        input_direction = (input_direction[X],input_direction[Y] - 1)
    if is_input_pressed[pygame.K_s]:
        input_direction = (input_direction[X],input_direction[Y] + 1)
    if is_input_pressed[pygame.K_d]:
        input_direction = (input_direction[X] + 1,input_direction[Y])
    
    target_pos = (input_direction[X] + player_pos[X],input_direction[Y] + player_pos[Y])
    if not mydata[target_pos[X]][target_pos[Y]]:
        player_pos = target_pos

def draw_maze(data):
    rect = wall_sprite.get_rect()
    for i in range(int(SCREEN_WIDTH / TILE_SIZE)):
        for j in range(int(MAZE_HEIGHT / TILE_SIZE)):
            if data[i][j]:
                screen.blit(wall_sprite, rect.move(i * TILE_SIZE, j * TILE_SIZE))

def draw_bottom_bar():
    # background color
    pygame.draw.rect(screen, "azure4", pygame.Rect(0, MAZE_HEIGHT, SCREEN_WIDTH, BOTTOM_BAR_SIZE))
    # button shape
    pygame.draw.rect(screen, "lightgreen", button_rect, 0, 4)
    # button text
    if pygame.font:
        screen.blit(pygame.font.SysFont("cambria", 24).render("Generate new maze", True, "palegreen4"), button_rect)

def draw_player():
    rect = player_sprite.get_rect()
    screen.blit(player_sprite, rect.move(player_pos[X] * TILE_SIZE, player_pos[Y] * TILE_SIZE))

## Main game loop
while running:
    for event in pygame.event.get():
        # termination handling
        if event.type == pygame.QUIT:
            running = False

    mouse_pos = pygame.mouse.get_pos()
    if pygame.mouse.get_pressed(num_buttons=3)[0] and button_rect.collidepoint(mouse_pos):
        if not button_already_pressed:
            print("generating new maze...")
            mydata = generate_level()
            player_pos = (0, 0)
            while mydata[player_pos[X]][player_pos[Y]]:
                player_pos = (random.randrange(len(mydata)), random.randrange(len(mydata[0])))
            button_already_pressed = True
    else:
        button_already_pressed = False

    player_input()

    #drawing calls
    screen.fill("azure3")

    draw_maze(mydata)
    draw_bottom_bar()
    draw_player()

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
