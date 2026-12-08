
def main():
    m=int(input("Enter Mass: "))
    print("E= ",Einstein(m))
def Einstein(m=0):
    return round(m*(300000000**2))
main()