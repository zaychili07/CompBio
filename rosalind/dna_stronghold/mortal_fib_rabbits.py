'''
Given: Positive integers n≤100
 and m≤20.

Return: The total number of pairs of rabbits that will remain after the n-th month if all rabbits live for m months.
'''

n = 83
m = 19

ages = [1] + [0] * (m - 1)  # first month is done
for month in range(2, n + 1): # we start at month 2
    newborns = sum(ages[1:]) # remove the first month, the rabbits are too young to start breeding
    ages = [newborns] + ages[:-1] # add up the new borns and ages but remove the last month due to end of life

print(sum(ages)) #add em up