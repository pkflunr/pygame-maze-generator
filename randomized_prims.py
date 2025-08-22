import random

# enum for bitflags (which i'm using because it's shorter than declaring a class)
LEFT, RIGHT, UP, DOWN = 0, 1, 2, 3

X, Y = 0, 1

# bitflag helper functions
def bit_unflagged(flags, n) -> bool:
    return flags & (1 << n) == 0 # returns true if the nth-rightmost bit of flags is 1

def flag_bit(flags, n) -> int:
    return flags | (1 << n) # returns flags with bit n turned on

# returns the vector2 neighbor in the given direction
def get_neighbor(position, direction):
    match direction:
        case 0: # left
            return (position[X] - 1, position[Y])
        case 1: # right
            return (position[X] + 1, position[Y])
        case 2: # up
            return (position[X], position[Y] - 1)
        case 3: # down
            return (position[X], position[Y] + 1) # positive y is down

def in_bounds(position, x, y):
    return position[X] >= 0 and position[X] < x and position[Y] >= 0 and position[Y] < y

# runs randomized prim's algorithm on a grid of size (x,y) and returns a 2D array of bitflags
def randomized_prims(x, y) -> list:
    # normally, prim's algorithm is run on a graph. because we are doing it on a grid, we already know each node is connected to its left, right, up and down neighbors (unless that neighbor is out of bounds)
    # initialize output array
    data = [[0 for i in range(y)] for j in range(x)]

    # choose a random starting position and visit it, adding all of its edges to candidate list
    start = (random.randrange(x), random.randrange(y))

    visited = [start]
    candidate_edges = []
    used_edges = []
    for direction in [LEFT, RIGHT, UP, DOWN]:
        neighbor = get_neighbor(start, direction)
        if in_bounds(neighbor, x, y):
            candidate_edges.append((start, neighbor))

    # until there are no more candidate edges:
    while len(candidate_edges) != 0:
        # grab the edge with the least weight (randomized Prim's so just a random edge)
        random.shuffle(candidate_edges)
        random_edge = candidate_edges.pop(0)
        # count how many of the nodes in this edge have been visited 
        num_visited = 0
        for node in random_edge:
            if node in visited:
                num_visited += 1
        # if exactly one has been visited, add this edge to the tree and visit the unvisited node, adding its edges to candidate list
        if num_visited == 1:
            used_edges.append(random_edge)
            for node in random_edge:
                if node not in visited:
                    visited.append(node)
                    for direction in [LEFT, RIGHT, UP, DOWN]:
                        neighbor = get_neighbor(node, direction)
                        if in_bounds(neighbor, x, y):
                            candidate_edges.append((node, neighbor))
    
    # now used_edges contains every edge we use in our spanning tree
    # convert each edge into more usable output data with our bitflags
    for edge in used_edges:
        # bit of a doozy
        # edge contains two nodes, edge[0] and edge[1]
        # each node is a 2-tuple representing a vector position
        # for each of the cardinal directions we want to check, for both nodes, if the other node is a neighbor in that direction
        # if it is, we want to edit the corresponding bitflag in the data to reflect that
        for direction in [LEFT, RIGHT, UP, DOWN]:
            if get_neighbor(edge[0], direction) == edge[1]:
                data[edge[0][X]][edge[0][Y]] = flag_bit(data[edge[0][X]][edge[0][Y]], direction)
            if get_neighbor(edge[1], direction) == edge[0]:
                data[edge[1][X]][edge[1][Y]] = flag_bit(data[edge[1][X]][edge[1][Y]], direction)

    return data