# Input from user
base = int(input("Enter the base number: "))
n = int(input("Enter number of terms: "))

print("Power Series:")

# Loop to generate powers
for i in range(1, n + 1):
    power = base ** i
    print(power, end=" ")
