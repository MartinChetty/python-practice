def mul(num):
    return lambda x : x*num
n=int(input("Enter the multiplication table number: "))
math_table=mul(n)
for i in range(1,11):
    print(n,"x",i,"=",math_table(i))