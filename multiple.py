first = int(input("Enter first integer\n"))
second = int(input("Enter second integer\n"))

if second == 0:
    print("Cannot check with zero")
elif first % second == 0:
    print("The number %d is multiple of the number %d" % (first, second))
else:
    print("The number %d is not multiple of the number %d" % (first, second))
