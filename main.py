import random
flips = int(input("How many times would you like to simulate the coin flip? "))

#count how many times the coin has been flipped, and the outcomes
count = 0
heads = 0
tails = 0

#simulate flipping a coin 50 times
while count <= (flips - 1):
    number = random.randint(1, 2) 
    count = count + 1
    if number == 1:
        heads = heads + 1
    else:
        tails = tails + 1

#calculate odds
chance_heads = round(heads/count, 2)
chance_tails = round(tails/count, 2)


print("the number of flips was " + str(count))
print("the simulated chance of getting heads is " + str(chance_heads))
print("the simulated chance of getting heads is " + str(chance_tails))
