# Find the smallest number in a list using a loop

n=int(input("Enter the number of elements: "))
arr=[]
for i in range(n):
  num=int(input(f"Enter number {i+1}:"))
  arr.append(num)
small_num = arr[0]

for num in arr:
  if num<small_num:
    small_num=num
print("The smallest number is:",small_num)