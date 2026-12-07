# Q2. Taylor series for ln((1+x)/(1-x)) - separate files, print the value

# Taylor series expansion for a logarithmic function (for -1 < x < 1) is given as
# ln((1+x)/(1-x)) = 2x + (2/3)x3 + (2/5)x5 + (2/7)x7 ...
# Write this function (def) in a file called Q1_func.py. From another file, named Q1.py, call this
# function by providing the value for the argument x, and print the value of ln((1+x)/(1-x)).

def seriesCal(x, layer):
    total = 0
    for i in range(0,layer + 1):
        n = 2 * i + 1
        total += (x ** n ) / n 
    return total

x = float(input("Enter the input:"))
if x > -1 and x < 1: 
    print(seriesCal(x, 7))
else:
    print("please do not repeat this thing")