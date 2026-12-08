def km_to_miles(dis=0.0):
    return round(dis/1.609,2)
def miles_to_km(dis=0.0):
    return round(dis*1.609,2)

def main():
    choice=input("1.km-->miles\n2.miles-->km\nchoose (1/2): ")
    Dis=float(input("Enter Distance value to convert: "))
    if choice=='1':
        print(Dis,"km= ",km_to_miles(Dis)," miles")
    elif choice=='2':
        print(Dis,"miles= ",miles_to_km(Dis)," Km")
    else:
        print("invalid input")

main()
    