# =====================================================================
# Rosalind INI2: Variables and Some Arithmetic (Python Village)
# =====================================================================
#
# THE PROBLEM
#   You get two whole numbers a and b. Print a squared plus b squared.
#   Rosalind sample:  a = 3, b = 5   ->   3*3 + 5*5 = 9 + 25 = 34
#
# THE BIG IDEA
#   Store each number in a variable, do the math, print it. That's it.
#   The numbers are typed straight into the code instead of read from a file.
#   (Note: the "881 900" below was an older dataset; the code uses 923 and 914.)
#
# WHEN TO USE THIS AGAIN
#   Any time you need quick math on a few given numbers. The ** power operator
#   shows up constantly (e.g. growth formulas, probabilities like 0.5 ** n).
# =====================================================================

# 881 900
a = 923          # no type needed: Python figures out it's an int (Java would need "int a = 923;")
b = 914
c = a**2 + b**2  # ** means "to the power of" (like ^ in R). Careful: ^ in Python is something else (XOR)!
print (c)        # print( ) shows the result, like System.out.println in Java


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   x = 5         make a variable (no type declaration, no semicolon)
#   a ** 2        a to the power of 2  (R: a^2, Java: Math.pow(a, 2))
#   print(x)      show a value on the screen
# ---------------------------------------------------------------------
