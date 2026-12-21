def main():
    exp=str(input("Expression: "))
    exp=exp.lstrip().rstrip().split(" ")
    n1, op, n2=exp
    n1=float(n1)
    n2=float(n2)

    if op=="+":
        print(add(n1,n2))
    elif op=="-":
        print(sub(n1,n2))
    elif op=="/":
            print(div(n1,n2))
    elif op=="*":
            print(mul(n1,n2))
    else:
         print("Invalid Expression")

def add(n,m):
    return n+m
def sub(n,m):
    return n-m
def mul(n,m):
    return n*m
def div(n,m):
    return n/m

main()