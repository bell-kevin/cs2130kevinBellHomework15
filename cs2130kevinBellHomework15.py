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

    # Problem 1
    prob1 = sum(Binomial(10, i, 3/60) for i in range(2))
    print("\n60 cars at a dealer, 3 dead batteries.  If we check 10, what is")
    print(f"the probability no more than 1 will have a dead battery?")
    print(f"        Probability is: {prob1:.6f}")

    # Problem 2
    prob2 = sum(Binomial(20, i, 0.08) for i in range(3))
    print("\nAuto recall: 8% have defect.  If we test 20, what is probability")
    print(f"that at most 2 will have the defect?")
    print(f"        Probability is: {prob2:.6f}")
    print(f"\nThanks!!")
    print(f"Test value for student binomial: B(20,2,0.08): {Binomial(20, 2, 0.08):.6f}\n")

if __name__ == "__main__":
    main()