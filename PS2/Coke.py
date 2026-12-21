def main():
    x=50
    while(x>=0):
        print("Amount Due: ",x)
        v=int(input("Insert Coins: "))
        if v in [5,10,25]:
            x=x-v
    print("Change Owed: ",x*-1)


main()