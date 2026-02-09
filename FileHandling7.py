#Using 'with' syntax..
with open("File(demo1).txt","r") as f:
    data=f.read()
    print(data)

#with open("File(demo1).txt","w") as f:
#    f.write("New Data")