def main():
    x = input("CamelCase: ")
    result = x[0].lower()
    for i in range(1, len(x)):
        if x[i] != x[i].lower():
            result += "_" + x[i].lower()
        else:
            result += x[i]
    print(result)



main()