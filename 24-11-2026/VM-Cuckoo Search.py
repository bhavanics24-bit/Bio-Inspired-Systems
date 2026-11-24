
import random

# CPU requirements of virtual machines
vm = [2, 4, 3, 5, 2]

# CPU capacity of physical machines
pm = [8, 8, 8]

# Fitness function
def fitness(solution):
    usage = [0, 0, 0]

    for i in range(len(vm)):
        usage[solution[i]] += vm[i]

    for i in range(3):
        if usage[i] > pm[i]:
            return 999

    return sum(1 for x in usage if x > 0)

# Initialize nests
nests = []

for i in range(10):
    nest = [random.randint(0, 2) for j in range(5)]
    nests.append(nest)

# Cuckoo Search
for iteration in range(50):

    for i in range(10):

        new = nests[i].copy()

        # Change random VM allocation
        pos = random.randint(0, 4)
        new[pos] = random.randint(0, 2)

        if fitness(new) < fitness(nests[i]):
            nests[i] = new

# Find best solution
best = min(nests, key=fitness)

# Display result
print("VIRTUAL MACHINE RESOURCE ALLOCATION")
print("------------------------------------")

for i in range(5):
    print("VM", i+1, "allocated to PM", best[i]+1)

print("------------------------------------")
print("Minimum Active Physical Machines:",
      fitness(best))
