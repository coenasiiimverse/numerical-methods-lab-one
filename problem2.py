#reverse a string using a loop

st=input("Enter a string:")
reverse_st=''
i=len(st)-1
while i>=0:
  reverse_st += st[i]
  i=i-1
  

print("Reversed string:",reverse_st) 