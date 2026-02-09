#take the proramming names and remove all the dulicates
'''lst=list(input("Enter the programming names:").split())
print(lst)
print(set(lst))'''

#print the no.of duplicates in the list
'''st=list(map(int,(input("Enter the list elements:").split())))
lst_len=len(lst)
st=set(lst)
st_len=len(st)
print("The no.of duplicates number in the list is:",lst_len - st_len) '''

#given 3 set of roll numbers of students who play hockey,football and cricket.
#print the roll numbers according to the below conditions
#1.who play any game
#2.who play all 3 games
#3.who play only hockey
#4.who play either football or cricket but not both
 
h=set(map(int,input("Enter the roll number who plays hockey:").split()))
f=set(map(int,input("Enter the roll number who plays football:").split()))
c=set(map(int,input("Enter the roll number who plays cricket:").split()))

print("Played any game:",h | f | c)
print("Played all 3 game:",h & f & c)
print("Played only hockey game but not football and cricket:",h-(f|c))
print("Played either football or cricket but not both:",f^c)