def C_F(temp=0.0):
    return round((temp*9/5)+32.0,2)
def F_C(temp=0.0):
    return round((temp-32)/(9/5),2)

def main():
    choice=input("1.Celsius-->Farenheit\n2.Farenheit-->Celsius\nchoose (1/2): ")
    temp=float(input("Enter Temprature value to convert: "))
    if choice=='1':
        print(temp,"C= ",C_F(temp)," F")
    elif choice=='2':
        print(temp,"F= ",F_C(temp)," C")
    else:
        print("invalid input")

main()
    