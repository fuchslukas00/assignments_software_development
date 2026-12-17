
# define the example input to use for testing the function
example_input = [
[1.0, None, 3.0],
[None, None, 2.0],
[4.0, 5.0, None]
]


# helper function to store all points, that are not none, in a list ('points') 
# each point is a tuple with the row id, coloumn id and the value itself
# the row id and coloumn id are treated like coordinates, and subsequently used to calculate the distance between points
def get_points(grid):
    points = []
    row_id = 0
    for row in grid:
        col_id = 0
        for value in row:
            if value != None:
                points.append((row_id, col_id, value))
            col_id += 1
        row_id += 1
    return points


# helper function for the euclidian distance betwee points
# input are two points with two values each. 
def euclidian_distance(point1, point2):
    return ((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2) ** 0.5


# helper function that actually calculates the idw
# Takes the row and column id of an empty cell and the list of known points as input
# executes distance function for the input cell and all known points in a loop
# each known point gets a weight, which depends on distance
# two variables (top and bottom)are used to sum up the weighted values and weights
# returns the weighted average
def calculate_idw(row_id, col_id, points):
    top = 0      
    bottom = 0    
    for point in points:
        distance = euclidian_distance((row_id, col_id), point)
        weight = 1 / distance ** 2
        top += weight * point[2]
        bottom += weight
    return top / bottom

# definition of themain function
# Loops through the grid and executes the calculate_idw helper function for each empty cell
# Returns a new grid of the same size without None values
def idw(grid):
    points = get_points(grid)
    result = []
    row_id = 0
    for row in grid:
        new_row = []
        col_id = 0
        for value in row:
            if value == None:
                value = calculate_idw(row_id, col_id, points)
            new_row.append(value)
            col_id += 1
        result.append(new_row)
        row_id += 1
    return result


# test the functions with the example input
print(idw(example_input))
            

