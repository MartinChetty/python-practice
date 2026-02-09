#function is present within the other function..
#Inner Function: The fucntion which is inside the other function
#Outer Function: The function which is ouside the other funciton

def outer():
    print("Inside outer()")

    def inner():
        print("Inside inner()")
    #inner()
    return inner
in_ref=outer()
in_ref()