
#maths  terms python language -------------------------------------------------------------------------------------------

#1)
#Addition,
#Subtraction,
#Multiplication,
#Division
a, b = 10, 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b) 
print("Floor Division:", a // b)
print("Modulus (Remainder):", a % b)
print("Power:", a ** b)


#2)
#Square Root,
#Factorial,
#Absolute Value
import math

print("Square root:", math.sqrt(25))
print("Factorial:", math.factorial(5))
print("Absolute value:", abs(-10))

#3)
#Trigonometry
import math

import math

angle = math.radians(30)  # convert degrees to radians
print("sin(30°):", math.sin(angle))
print("cos(30°):", math.cos(angle))
print("tan(30°):", math.tan(angle))

#angle = math.radians(30)          
#print("Sine:", math.sin(angle))  
#print("Cosine:", math.cos(angle))
#print("Tangent:", math.tan(angle)) can also write like this 


#4)
#Logarithms & Exponentials
import math
print("Natural Log(ln):", math.log(10))
print("Base 10 Log:", math.log10(10))     #log base 10:
print("Exponential (e^x):", math.exp(1))

#5)
#Number Theory (GCD, LCM, Prime Check)
import math

# GCD & LCM
print("GCD of 24 and 36:", math.gcd(24, 36))
print("LCM of 24 and 36:", math.lcm(24, 36))

# Prime Check
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

print("Is 29 prime?", is_prime(29))

#6)Geometry (Area & Perimeter)
import math

# Circle
r = 5
print("Circle Area:", math.pi * r**2)
print("Circle Perimeter:", 2 * math.pi * r)

# Rectangle
l, w = 10, 4
print("Rectangle Area:", l * w)
print("Rectangle Perimeter:", 2 * (l + w))

#7)Statistics
import statistics

data = [12, 25, 37, 44, 59, 612, 715]

print("Mean:", statistics.mean(data))
print("Median:", statistics.median(data))
print("Mode:", statistics.mode(data))
print("Standard Deviation:", statistics.stdev(data))

#8)Probability (Random Numbers & Dice Simulation)

import random

print("Random number (0-1):", random.random())
print("Random integer (1-6):", random.randint(1, 6))

# Dice Roll Simulation
dice = [random.randint(1, 6) for _ in range(10)]
print("10 Dice Rolls:", dice)

#9) Linear Algebra (NumPy)
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 3]])

print("Matrix Addition:\n", A + B)
print("Matrix Multiplication:\n", np.dot(A, B))
print("Determinant:", np.linalg.det(A))
print("Inverse:\n", np.linalg.inv(A))

#10)Calculus (SymPy)
import sympy as sp

x = sp.symbols('x')

# Differentiation
expr = x**3 + 2*x**2 + x
print("Derivative:", sp.diff(expr, x))

# Integration
print("Integral:", sp.integrate(expr, x))

# Limit
print("Limit:", sp.limit(expr, x, 2))

# Solve Equation
equation = sp.Eq(x**2 - 4, 0)
print("Equation Solution:", sp.solve(equation, x))


