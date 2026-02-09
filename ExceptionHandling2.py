#Providing our own Exception..

print("Exception Started Normally..")
lst=[10,20,0,40,50]
d={1:'c',2:'java',3:'python',4:'c++'}
try:
    r=int(input("Enter the rank of the language:"))
    print(d[r])
    num=int(input("Enter the index of numerator:"))
    den=int(input("Enter the index of denominator:"))
    print(lst[num]/lst[den])

#except:
#   print("Hey! there was an issue..")

except KeyError:                                #This three except are Specific Handlers 
    print("Key does not Exist..")
except IndexError:
    print("Index out of bounds..")
except ZeroDivisionError:
    print("Division by Zero")
except:                                         #This except is Generic Handlers
   print("Hey! some issue occured..")

print("Execution Terminated Normally..")