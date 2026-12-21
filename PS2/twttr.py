def main():
    x = input("Input: ")
    result = ""
    for i in x:
        if i.lower() not in ['a','e','i','o','u']:
            result +=i
        else:
            continue
    print("output: ",result)



main()