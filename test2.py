def r_num(x): # recursive function
  if x <=0:
    print(0)
  else:
    print(x)
    r_num(x-1)

r_num(5)
print("End of the code")
