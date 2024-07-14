<a name="readme-top"></a>

![p](https://github.com/bell-kevin/cs2130kevinBellHomework15/blob/main/Screenshot%20from%202024-07-14%2015-11-28.png)

# Program - Discrete Probability: Working with large and small populations

I recommend you use the permutations and combinations code you wrote for your previous assignment.  Write a C, C++, Python, or Java program to implement each of the following functions.  For each function, use a long long datatype for all integer variables and a double datatype for all decimal variables.

 For this problem we will be exploring some concepts in discrete probability and counting.  You will need to create the following functions: 

    Permutations(N,X): This function returns the number of ways X objects can be drawn from N objects in a particular order.
    
    Combinations(N,X): This function returns the number of ways X objects can be drawn from N objects ignoring the order in which the objects are drawn.
    
    Binomial(N,K,P): This function returns the binomial distribution probability of having K successes in N independent trials, where P is the probability of a success in each trial.

Use the above functions in one main programs to solve the following problems:

    A an auto-dealer's lot has 60 used cars, and we know 3 have dead batteries (5%). If we send a technician out to start 10 cars, what is the probability that no more than 1 car fails to start?
    
    Suppose an auto manufacturer knows 8% of the cars from the last 5 years have a particular defect.  If a dealer tests a sample of 20 cars, what is the probability that the sample will contain at most 2 defective cars?

 

Sample output (NOTE: if your answers differ you have a logic error in your program):

60 cars at a dealer, 3 dead batteries.  If we check 10, what is
the probability no more than 1 will have a dead battery?
        Probability is: 0.930742

Auto recall: 8% have defect.  If we test 20, what is probability
that at most 2 will have the defect?
        Probability is: 0.787946

Thanks!!
Test value for student binomial(20,2,0.08):  0.271091

 

Please turn in only your source code.
Large and Small populations		
Large and Small populations
Criteria	Ratings	Pts
Program compiles without errors
	
12 pts
Full Marks
9 pts
No more than 3 minor errors preventing compilation
6 pts
Major modifications needed to compile
0 pts
No Marks
	
/ 12 pts
Correct use of C/C++/Java statements
	
8 pts
Full Marks
0 pts
No Marks
	
/ 8 pts
Binomial and Combination functions correctly implemented
	
10 pts
Full Marks
5 pts
Only one function implemented correctly
0 pts
No Marks
	
/ 10 pts
Program appropriately commented
	
10 pts
Full Marks
8 pts
Header comments, but limited inline comments
6 pts
No header block, but good inline comments
4 pts
No header comment block and few inline comments
0 pts
No comments
	
/ 10 pts
Outputs are formatted and easy to read:
	
4 pts
Full Marks
0 pts
No Marks
	
/ 4 pts
Correct method use for Car lot with 60 cars
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Correct method used for auto manufacturer with 8% defect rate.
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Total Points: 0

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
