
import random

# Test cases and their coverage values
test_cases = [10, 20, 30, 40, 50]

# Fitness function
def fitness(solution):
    return sum(test_cases[i] for i in range(5) if solution[i] == 1)

# Initialize wolf population
wolves = []

for i in range(5):
    wolf = [random.randint(0, 1) for j in range(5)]
    wolves.append(wolf)

# Grey Wolf Optimization
for iteration in range(20):

    wolves.sort(key=fitness, reverse=True)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    for wolf in wolves[3:]:
        for j in range(5):
            wolf[j] = random.choice([
                alpha[j], beta[j], delta[j]
            ])

# Best solution
wolves.sort(key=fitness, reverse=True)
best = wolves[0]

print("Optimized Test Cases:")
for i in range(5):
    if best[i] == 1:
        print("Test Case", i+1, "Selected")

print("Total Coverage:", fitness(best))
