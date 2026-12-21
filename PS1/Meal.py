def main():
    x=convert(input("What time is it: "))
    if 8 >= x >= 7:
        print("Breakfast time")
    elif 13 >= x >= 12:
        print("Lunch time")
    elif 19 >= x >= 18:
        print("Dinner time")
    else:
        return



def convert(time):
    hours, min = str(time).split(":")
    hours=float(hours)
    min=float(min)/60.0
    return hours+min

    


if __name__ == "__main__":
    main()


