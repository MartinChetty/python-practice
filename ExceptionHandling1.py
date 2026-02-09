#Normal Terminaton..

print("Secure Connection has been Established to Bank Server..")
try:
    p= int(input("Enter the principle amount:"))
    t= int(input("Enter the Duration:"))
    r=10
except:
    print("Please provide a Correct Values..")
else:
    si=(p*t*r)/100
    print("Simple Interest:",si)
print("Secure Connection has been Closed to the Bank Server..") #Critical Statement..