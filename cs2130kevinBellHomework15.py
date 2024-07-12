"""
Kevin Bell
Program - Discrete Probability: Working with large and small populations
CS 2130
Dr. Mark Huson
File: cs2130kevinBellHomework15.py

This program calculates permutations, combinations, and binomial probabilities 
to solve problems related to the likelihood of car battery failures and auto defects.
"""

import math

# Function to calculate permutations
def Permutations(N, X):
    return math.factorial(N) // math.factorial(N - X)

# Function to calculate combinations
def Combinations(N, X):
    return math.factorial(N) // (math.factorial(X) * math.factorial(N - X))

# Function to calculate binomial distribution probability
def Binomial(N, K, P):
    return Combinations(N, K) * (P ** K) * ((1 - P) ** (N - K))

def main():
    # Test the functions
    print("\nCheck for correctness of functions:")
    print(f"permutations: P(35,12) = {Permutations(35, 12):,}")
    print(f"combinations: C(23,11) = {Combinations(23, 11):,}")
    print(f"binomial: B(20,2,0.08) = {Binomial(20, 2, 0.08):.6f}")

    # Problem 1
    prob1 = sum(Binomial(10, i, 3/60) for i in range(2))
    print(f"\nProbability that no more than 1 car fails to start: {prob1:.6f}")

    # Problem 2
    prob2 = sum(Binomial(20, i, 0.08) for i in range(3))
    print(f"\nProbability that the sample will contain at most 2 defective cars: {prob2:.6f}")

if __name__ == "__main__":
    main()
