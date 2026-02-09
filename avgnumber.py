from functools import reduce

nums=input("Enter the numbers:").split()
lst=list(map(int,nums))
res=reduce(lambda x,y:x+y,lst)
avg=res/len(lst)
print("The avg number:","{0:.4f}".format(avg))