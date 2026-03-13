# Program start
n1 = int(input("Enter a positive whole number:\n"))
n2 = int(input("Enter another positive whole number:\n"))
# Creating the GCD command
def gcd():
  """Whichever number is bigger gets divided. The remainder becomes the smaller number and the original smaller number is the new larger number."""
  if n1 >= n2: # Case for n1 is larger or both numbers are equal
    q, r = n1 % n2
    if r == 0:
      gcd = n2
    else:
      n1 = n2
      n2 = r
  elif n1 < n2: # case for n2 is larger
    q, r = n2 % n1
    if r == 0:
      gcd = n1
    else:
      n2 = n1
      n1 = r
  else:
    print("Error") # error case
  # when complete:
  if r == 0:
    print(f"The GCD is {gcd}")
  gcd() # run again
# run gcd
gcd()
# Program end