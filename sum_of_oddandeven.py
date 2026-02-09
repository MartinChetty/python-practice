even_sum=0
odd_sum=0
n=int(input("Enter the number: "))
for i in range(1,n+1):
    if i%2==0:
        even_sum += i
        continue
    odd_sum += i
print("The sum of even number:",even_sum)
print("The sum of odd number:",odd_sum)