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

# Function to calculate combinations
def Combinations(N, X):
    if X > N:
        return 0
    return math.factorial(N) // (math.factorial(X) * math.factorial(N - X))

# Function to calculate binomial distribution probability
def Binomial(N, K, P):
    combination = Combinations(N, K)
    prob = combination * (P ** K) * ((1 - P) ** (N - K))
    return prob

# Function to calculate hypergeometric distribution probability
def Hypergeometric(N, K, n, k):
    return (Combinations(K, k) * Combinations(N - K, n - k)) / Combinations(N, n)

def main():
    # Problem 1: Probability that no more than 1 car fails to start
    N1 = 60  # total cars
    X1 = 3   # cars with dead batteries
    T1 = 10  # cars tested

    # Calc. hypergeometric probabil. for 0 & 1 dead battery separately & sum probabilities
    prob1_0 = Hypergeometric(N1, X1, T1, 0)
    prob1_1 = Hypergeometric(N1, X1, T1, 1)
    prob1 = prob1_0 + prob1_1

    print("\n60 cars at a dealer, 3 dead batteries.  If we check 10, what is")
    print(f"the probability no more than 1 will have a dead battery?")
    print(f"        Probability is: {prob1:.6f}")

    # Problem 2: Probability that at most 2 cars have the defect
    N2 = 20  # cars tested
    P2 = 0.08  # probability of a car having a defect
    
    # Sum the probabilities for 0, 1, and 2 defective cars
    prob2 = sum(Binomial(N2, i, P2) for i in range(3))
    print("\nAuto recall: 8% have defect.  If we test 20, what is probability")
    print(f"that at most 2 will have the defect?")
    print(f"        Probability is: {prob2:.6f}")

    # Test value for student binomial function
    print(f"\nThanks!!")
    print(f"Test value for student binomial: B(20,2,0.08): {Binomial(20, 2, 0.08):.6f}\n")

if __name__ == "__main__":
    main()
