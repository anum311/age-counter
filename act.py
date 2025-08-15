def enterage(age):
    if age < 0:  # condition 1
        raise ValueError("Only positive integers are allowed")
    if age % 2 == 0:  # condition 2
        print("Age is even")
    else:
        print("Age is odd")

try:
    num = int(input("Enter your age: "))
    enterage(num)

# Handles value error exception
except ValueError:
    print("Only positive integers are allowed")

except:
    print("Something is wrong")
