
import random
from concurrent.futures import ThreadPoolExecutor

test_cases = [
    [8, 9, 4], [7, 8, 3], [9, 7, 5],
    [6, 9, 2], [8, 6, 3], [5, 8, 2],
    [9, 9, 6], [7, 7, 2], [6, 6, 1],
    [8, 8, 4]
]

NUM_TESTS = len(test_cases)
POPULATION_SIZE = 20
GENERATIONS = 50
MAX_TESTS = 3

random.seed(42)

# Step 1: Initialize population
def initialize_cells():
    population = []

    for _ in range(POPULATION_SIZE):
        cell = [0] * NUM_TESTS
        selected = random.sample(
            range(NUM_TESTS),
            random.randint(1, MAX_TESTS)
        )

        for i in selected:
            cell[i] = 1

        population.append(cell)

    return population


# Step 2: Evaluate fitness
def evaluate_fitness(cell):
    selected = [i for i in range(NUM_TESTS) if cell[i] == 1]

    if len(selected) == 0 or len(selected) > MAX_TESTS:
        return -1e9

    coverage = sum(test_cases[i][0] for i in selected)
    bugs = sum(test_cases[i][1] for i in selected)
    time = sum(test_cases[i][2] for i in selected)

    return 0.45 * coverage + 0.45 * bugs - 0.10 * time


# Step 3: Find neighbors
def find_neighbors(population, i):
    n = len(population)

    return [
        population[(i - 1) % n],
        population[(i + 1) % n]
    ]


# Step 4: Generate new solution
def generate_solution(cell, best_neighbor):
    new_cell = cell.copy()

    different = [i for i in range(NUM_TESTS)
                 if cell[i] != best_neighbor[i]]

    if different:
        pos = random.choice(different)
        new_cell[pos] = best_neighbor[pos]

    if random.random() < 0.3:
        pos = random.randrange(NUM_TESTS)
        new_cell[pos] = 1 - new_cell[pos]

    while sum(new_cell) > MAX_TESTS:
        selected = [i for i in range(NUM_TESTS) if new_cell[i] == 1]
        new_cell[random.choice(selected)] = 0

    if sum(new_cell) == 0:
        new_cell[random.randrange(NUM_TESTS)] = 1

    return new_cell


# Process each cell
def process_cell(args):
    i, old_population = args

    cell = old_population[i]
    neighbors = find_neighbors(old_population, i)

    best_neighbor = max(neighbors, key=evaluate_fitness)
    new_solution = generate_solution(cell, best_neighbor)

    if evaluate_fitness(new_solution) > evaluate_fitness(cell):
        return new_solution

    return cell.copy()


# Step 5: Parallel optimization
def parallel_cellular_optimization():
    population = initialize_cells()

    global_best = max(population, key=evaluate_fitness).copy()

    with ThreadPoolExecutor() as executor:
        for generation in range(GENERATIONS):

            old_population = [cell.copy() for cell in population]

            population = list(executor.map(
                process_cell,
                [(i, old_population) for i in range(POPULATION_SIZE)]
            ))

            current_best = max(population, key=evaluate_fitness)

            if evaluate_fitness(current_best) > evaluate_fitness(global_best):
                global_best = current_best.copy()

    return global_best


# Step 6: Display result
best_suite = parallel_cellular_optimization()

selected = [i for i in range(NUM_TESTS) if best_suite[i] == 1]

print("OPTIMIZED SOFTWARE TEST SUITE")
print("--------------------------------")
print("Selected Test Cases:", [i + 1 for i in selected])
print("Number of Tests:", len(selected))
print("Fitness Score:", round(evaluate_fitness(best_suite), 2))
print("Code Coverage:", sum(test_cases[i][0] for i in selected))
print("Bug Detection:", sum(test_cases[i][1] for i in selected))
print("Execution Time:", sum(test_cases[i][2] for i in selected))
