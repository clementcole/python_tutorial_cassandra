# SLOWER: Lots of individual operations
total = 0
for number in range(1000000):
    total += number

# FASTER: Using built-in functions (optimized for CPU)
total = sum(range(1000000))