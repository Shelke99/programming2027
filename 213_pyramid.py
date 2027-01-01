def pyramid(h):
    s = 10
    i = 1
    # while h > i:
    for i in range(1, h, 2):
        print(s * " ", i*"*")
        s -= 1
        i += 1
print(pyramid(10))
