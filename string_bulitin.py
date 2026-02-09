url=["https://www.google.com/","https://www.youtube.com/","http://www.xyz.com/","http://www.abc.org/","https://www.nasa.gov/","https://www.wikipedia.org/"]
for i in url:
    if i.startswith("https"):
        print(i)
    #if i[0:5:]=="https":
    #    print(i)
print()

for i in url:
    if i.endswith(("gov/","org/")):
        print(i)
    #if i[len(i)-4::]=="com/":
    #   print(i)