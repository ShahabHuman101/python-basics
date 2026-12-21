def main():
    x=str(input("Greeting: "))
    x=x.casefold()
    x=x.lstrip()
    if "hello" in x:
        print("$0")
    elif x[0]=="h":
        print("$20")
    else:
        print("$100")

main()