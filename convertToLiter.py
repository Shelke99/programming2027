# One litre is 0.2641729 gallon. Write a program to read the value in gallon and convert it in litre.
def convertToLiter(gallon):
    # liter1 = 0.2641729
    liter = (gallon // 0.2641729) 

    return liter
print(convertToLiter(0.5283458))