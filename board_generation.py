"""
Handle board generation for our game

nxm grid of square tiles, large ocean region, main content

"""
import random
import matplotlib.pyplot as plt
import numpy as np

def generate_board(rows=20, cols=30, seed=None):
    if seed is not None:
        random.seed(seed)
    #start by generating an nxm grid of water.
    board = [['W' for _ in range(cols)] for _ in range(rows)]
    #The top and bottom row of the board are always artic waste squares
    board[0] = ['A' for _ in range(cols)]
    board[-1] = ['A' for _ in range(cols)]

    #Next handle the artic water rows at the top and bottom
    for i in [1, rows - 2]:
        for j in range(cols):
            #random 20% check if we have an extra artic square poking out
            if random.random() < 0.2:
                board[i][j] = 'A'
     
    # Define continent rough horizontal position and width
    continent_width = cols // 3
    continent_center = random.randint(continent_width, cols - continent_width)
    continent_top = 3
    continent_bottom = rows - 3

    # Create an irregular continent using noisy horizontal bounds
    for i in range(continent_top, continent_bottom):
        width_variation = random.randint(-2, 2)
        center_shift = random.randint(-1, 1)
        current_width = max(4, continent_width + width_variation)
        current_center = min(max(continent_center + center_shift, current_width//2), cols - current_width//2 - 1)
        start_col = max(0, current_center - current_width // 2)
        end_col = min(cols, current_center + current_width // 2)

        for j in range(start_col, end_col):
            board[i][j] = 'L'

    # Add small random islands
    n_islands = random.randint(10, 20)
    for _ in range(n_islands):
        island_r = random.randint(3, rows - 4)
        island_c = random.randint(0, cols - 1)
        island_size = random.choice([1, 2, 3])
        for dr in range(-1, island_size):
            for dc in range(-1, island_size):
                rr, cc = island_r + dr, island_c + dc
                if 2 < rr < rows - 3 and 0 <= cc < cols and random.random() < 0.6:
                    board[rr][cc] = 'L'
    return board

"""Turn existing land tiles into special tiles
trees, plains, hills, mountains, deserts
"""
def add_special_tiles(board):
    rows, cols = len(board), len(board[0])
    for i in range(2, rows - 2):
        for j in range(cols):
            #check if we're on an existing land tile
            if board[i][j] == 'L':
                #Roll our special tile type (or keep as 'L')
                r = random.random()
                #Introduce slight desert bias near the center of the map
                lat_factor = ((i - (rows - 1)) * 2) #range[-1, 1]
                #Bias will have a bell shaped curve being strongest at 0 (near the center of the map)
                desert_bias = max(0, 1 - abs(lat_factor) ** 1.5)
                desert_prob = 0.05 * (0.5 + desert_bias * 1.5)
                if r < 0.01:
                    board[i][j] = 'M' #mountain, rarest tile
                elif r < 0.01 + desert_prob:
                    board[i][j] = 'D' #desert, bias towards center of the map
                elif r < 0.15:
                    board[i][j] = 'H' #hill squares, might be too common
                elif r < 0.30:
                    board[i][j] = 'P' #Plains square
                elif r < 0.50:
                    board[i][j] = 'T' #Trees

    #Apologize for what immabouttado
    #Now peform a pass and decide to enlarge mountains into ranges
    for i in range(2, rows - 2):
        for j in range(cols):
            if board[i][j] == 'M':
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < rows and 0 <= nj < cols:
                            #Check if tile is valid to be mountain, leave alone if special tile (other than hill!)
                            if board[ni][nj] in ('L', 'H') and random.random() < 0.3:
                                board[ni][nj] = 'M'
    return board

"""Functions below are for board visualization"""
#ASCII printing
def print_board(board):
    for row in board:
        print(''.join(row))


def visualize_board(board):
    color_map = {
        'W': (0.0, 0.0, 0.5),  # Dark blue water
        'A': (0.8, 0.9, 1.0),  # Arctic
        'L': (0.0, 0.6, 0.0),  # Grassland
        'T': (0.0, 0.4, 0.0),  # Forest
        'P': (0.3, 0.7, 0.3),  # Plains
        'H': (0.5, 0.4, 0.2),  # Hills
        'M': (0.4, 0.4, 0.4),  # Mountain
        'D': (0.9, 0.8, 0.3),  # Desert
    }

    n_rows, n_cols = len(board), len(board[0])
    img = np.zeros((n_rows, n_cols, 3))
    for i in range(n_rows):
        for j in range(n_cols):
            img[i, j] = color_map[board[i][j]]

    plt.imshow(img, interpolation='nearest')
    plt.axis('off')
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()


if __name__ == "__main__":
    #Parameters
    #The lucky numbers in my fortune cookie this week
    #"You never hesitate to tackle the most difficult problems"
    lucky_numbers = [3, 6, 8, 26, 38, 43]
    rows = 28
    cols = 32
    #Generate multiple boards to get a feel for our algorithm
    for seed in lucky_numbers:
        #Generate board
        board = generate_board(rows=rows, cols=cols, seed=seed)
        #Add special tiles
        board = add_special_tiles(board)
        print("Board generated for seed: ", seed)
        print(f"Board size: ({rows}x{cols})")
        print_board(board)
        visualize_board(board)