from itertools import *

with open ("rosalind_iprb.txt") as f:   #reads the file
    s = f.read().split()

# variable contains slots for the 3 numbers
k = int(s[0])
m = int(s[1])
n = int(s[2])

t = k + m + n # adds up the total of the integers to be used in the probability function


def probability(k, m, n): # fuction that calculates the probability of any given 3 numbers over its total value to give the probability
       t_1 = n/t * (n - 1)/(t - 1) * 1
       t_2 = m/t * (m - 1)/ (t - 1) * (1/4)
       t_3 = m/t * n/(t - 1) * 2 * 1/2
       return (1 - (t_1 + t_2 + t_3))

print(probability(k, m, n))
    

