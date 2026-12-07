# Write a program to read a file containing 3 numbers (one on each line). If the numbers represent the
# lengths of the sides of a triangle, then determine if it is a legitimate triangle. For a triangle to be valid,
# the sides must follow triangle inequality: a + b > c; b + c > a; c + a > b.

def validTraingle(file_name):
    with open(file_name,"r") as file:
        nums = list(map(float, file.read().split()))
        a,b,c = nums[0],nums[1],nums[2]
        print(a,b,c)

        if a + b > c and b + c > a and c + a > b:
            return True
        else:
            return False


        # return file.read()
print(validTraingle("input.txt"))