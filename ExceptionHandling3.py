#Providing Python Exception..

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

except KeyError as e:                                #This three except are Specific Handlers 
    print(e)
except IndexError as e:
    print(e)
except ZeroDivisionError as e:
    print(e)
except Exception as e:                                         #This except is Generic Handlers
   print(e)

print("Execution Terminated Normally..")