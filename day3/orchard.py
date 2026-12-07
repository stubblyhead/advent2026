from testcases import testcases

def makegrid(lines):
    grid = []
    lines = lines.split('\n')
    for l in lines:
        l = l + '.' * (len(l)-1)  # padding the grid makes it a lot easier to avoid out of range errors
        grid.append(list(l))
    for i in range(len(lines)-1):
        grid.append(list('.' * (2 * len(lines)-1)))
    return grid

def countsquares(grid):
    def tree_below(grid, row, col, dist):
        if grid[row+dist][col] == '#':
            return True
        else:
            return False
    count = 0
    for row in len(grid):
        for col in len(row):
            pass

            

if __name__ == '__main__':
    with open('./input') as f:
        lines = f.readlines()
        grid = makegrid(testcases[0][0])
        for i in grid:
            print(str(i))
    