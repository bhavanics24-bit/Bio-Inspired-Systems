
import random

# 1. Software project data
data = [
    [2, 10],
    [4, 20],
    [6, 30],
    [8, 40],
    [10, 50]
]

operations = ["+", "-", "*", "/"]

# 2. Create initial solution
def create_solution():
    a = random.randint(1, 5)
    b = random.randint(1, 5)
    op = random.choice(operations)
    return [a, op, "KLOC", b]

# 3. Predict effort
def predict(s, kloc):
    a, op, _, b = s

    if op == "+":
        return a + kloc + b
    elif op == "-":
        return a - kloc - b
    elif op == "*":
        return a * kloc * b
    else:
        return (a * kloc) / b

# 4. Calculate fitness
def fitness(s):
    error = 0

    for kloc, actual in data:
        error += abs(actual - predict(s, kloc))

    return error

# 5. Improve solution
def improve(s):
    new = s.copy()
    index = random.choice([0, 1, 3])

    if index == 1:
        new[index] = random.choice(operations)
    else:
        new[index] = random.randint(1, 10)

    return new

# 6. Create population
population = [create_solution() for _ in range(20)]

# 7. Evolve solutions
for generation in range(100):
    population.sort(key=fitness)
    best = population[0]

    new_population = [best]

    for i in range(19):
        candidate = improve(best)

        if fitness(candidate) < fitness(best):
            new_population.append(candidate)
        else:
            new_population.append(create_solution())

    population = new_population

# 8. Display best solution
best = min(population, key=fitness)

print("Best Effort Estimation Equation:")
print("Effort =", best[0], best[1], "KLOC", best[3])

print("Fitness:", fitness(best))

print("\nPredicted Effort:")
for kloc, actual in data:
    print("KLOC:", kloc,
          "Actual:", actual,
          "Predicted:", predict(best, kloc))
