import pygame
grid_size = 5
grid = [[0 for _ in range(grid_size)] for _ in range(grid_size)]
ash_timer = [[0 for _ in range(grid_size)] for _ in range(grid_size)]
colors = {0: (255,255,255), 1: (0,255,0), 2: (128,128,128), 3: (255,0,0)}

# green path
grid[3] = [1,1,1,1,1]
for i in range(3):
    grid[i][1] = 1
    grid[i][3] = 1

ASH_RECOVERY_DELAY = 2

def step_fire(grid, ash_timer):
    to_burn = []
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == 1:
                burning = (
                    (row > 0 and grid[row-1][col] == 3) or
                    (row < 4 and grid[row+1][col] == 3) or
                    (col > 0 and grid[row][col-1] == 3) or
                    (col < 4 and grid[row][col+1] == 3) or
                    (row == 3 and ((col == 0 and grid[3][4] == 3) or (col == 4 and grid[3][0] == 3)))
                )
                if burning: to_burn.append((row, col))
    for r in range(5):
        for c in range(5):
            if grid[r][c] == 3:
                grid[r][c] = 2
                ash_timer[r][c] = ASH_RECOVERY_DELAY
    for r, c in to_burn:
        grid[r][c] = 3
    for r in range(5):
        for c in range(5):
            if grid[r][c] == 2:
                ash_timer[r][c] -= 1
                if ash_timer[r][c] <= 0:
                    grid[r][c] = 1

pygame.init()
screen = pygame.display.set_mode((650, 650))
clock = pygame.time.Clock()

def draw_grid(grid):
    size = 650 // 5
    for r in range(5):
        for c in range(5):
            pygame.draw.rect(screen, colors[grid[r][c]], (c*size, r*size, size, size))
            pygame.draw.rect(screen, (0,0,0), (c*size, r*size, size, size), 1)

running = True
for c in range(5): grid[3][c] = 1
grid[3][0] = 3
grid[3][1] = 2
ash_timer[3][1] = ASH_RECOVERY_DELAY

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
    step_fire(grid, ash_timer)
    screen.fill((0,0,0))
    draw_grid(grid)
    pygame.display.flip()
    clock.tick(1)

pygame.quit()