#Dictionary comprehension..
'''lst=input("Enter the string with space:").split()
d={i:len(i) for i in lst}
print(d)
print("---------------------")
lst=list(map(int,input("Enter the list of the elements:").split()))
d={i:i**2 for i in lst if i%2==0}
print(d)
d={i:i**2 if i%2==0 else i**3 for i in lst}
print(d)'''

#separate conditions in keys and values..
lst=input("Enter the string with spaces:").split()
d={ (i.upper() if len(i) < 6 else i.lower()) : (len(i)**2 if len(i) % 2==0 else len(i)**3) for i in lst }
'''for i in lst:
    if len(i) < 6:
        if len(i) % 2==0:
            d[i.upper()]=len(i)**2
        else:
            d[i.upper()]=len(i)**3
    else:
        if len(i) % 2==0:
            d[i.lower()]=len(i)**2
        else:
            d[i.lower()]=len(i)**3'''
print(d)