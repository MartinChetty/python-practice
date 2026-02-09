#Exception Handling Mechanism..
def fun2():
    print("fun2() started execution..")
    try:
        num=int(input("Enter the Numerator:"))
        den=int(input("Enter the Denominator:"))
        res=num/den
        print(res)
    except ZeroDivisionError as e:
        print(e)
    print("fun2() finished execution normally..")

def fun1():
    print("fun1() started execution..")
    fun2()
    print("fun1() finished execution normally..")

def main():
    print("main() started execution..")
    fun1()
    print("main() finished execution normally..")


main()