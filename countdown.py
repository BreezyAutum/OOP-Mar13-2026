# Making the countdown
def countdown(n):
  """Counts down from n"""
  print(f"{n}!")
  n -= 1
  if n == 0:
    print("Countdown complete!\n")
  else:
    countdown(n)
# Program start
# Getting user's num
n = int(input("Enter a whole postive number to start the countdown:\n"))
# BEGIN THE COUNTDOWN!!!
countdown(n)
# Program end