# Program start
n1 = int(input("Enter a positive whole number:\n"))
n2 = int(input("Enter another positive whole number:\n"))
# Creating the GCD command
def gcd(n1, n2, R, gcd):
  """Whichever number is bigger gets divided. The remainder becomes the smaller number and the original smaller number is the new larger number."""
  if n1 >= n2: # Case for n1 is larger or both numbers are equal
    R = n1 % n2
    if R == 0:
      gcd = n2
    else:
      n1 = n2
      n2 = R
  elif n1 < n2: # case for n2 is larger
    R = n2 % n1
    if R == 0:
      gcd = n1
    else:
      n2 = n1
      n1 = R
  else:
    print("Error") # error case
  # when complete:
  if R == 0:
    print(f"The GCD is {gcd}")
  gcd(n1, n2, R, gcd)
  # End of defining gcd()
gcd(n1, n2, R, gcd) # I am a little confused why R isn't working.
# Program end