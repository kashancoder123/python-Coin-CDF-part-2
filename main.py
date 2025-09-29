import itertools

# All possible outcomes of 6 coins
coins = ['H', 'T']
outcomes = list(itertools.product(coins, repeat=6))

# Total outcomes
total = len(outcomes)

# Probability of each outcome
for outcome in outcomes:
    result = ''.join(outcome)
    print(f"Probability of {result} = 1/{total} = {1/total}")