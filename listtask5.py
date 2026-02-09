s=input("Enter the string:")
lst=s.split()
print(' '.join([lst[i].upper() if len(lst[i])>5 else lst[i].lower() for i in range(len(lst))]))
'''for i in range(len(lst)):
    if len(lst[i])>5:
        res.append(lst[i].upper())
    else:
        res.append(lst[i].lower())
print(' '.join(res))'''