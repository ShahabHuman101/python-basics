def main():
    print(convert(input("Enter a string: ")))

def convert(s):
    return s.replace(":)", "🙂").replace(":(", "🙁")

main()