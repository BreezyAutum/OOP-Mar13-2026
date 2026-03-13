num = int(input("Enter a positive whole number:\n"))
fact = 1
while num > 0:
  fact *= num
  num -= 1
print("Done:\n", fact)