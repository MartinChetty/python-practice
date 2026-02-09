class Demo:
    a=10 #two static variables created
    b=20
def main():
    print(Demo.a) #10
    print(Demo.b) #20
    Demo.a=100
    Demo.b=200
    print(Demo.a) #100
    print(Demo.b) #200

    d = Demo()
    print(d.a) #100
    print(d.b) #200

    d.a=1000 #two instance variables created
    d.b=2000
    print(d.a) #1000
    print(d.b) #2000
    print(Demo.a) #100
    print(Demo.b) #200
if __name__=='__main__':
    main()