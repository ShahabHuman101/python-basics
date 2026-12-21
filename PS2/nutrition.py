def main():
    food_nutrtion={
        "apple":"130",
        "avocado":"50",
        "banana":"110",
        "cantaloupe":"50",
        "Grapefruit":"60",
        "Grapes":"90",
        "honeydew melon":"50",
        "Cantaloupe":"90"
    }
    
    x=input("Food: ").lower()
    z=food_nutrtion.keys()
    if x in z:
        print(food_nutrtion[x])

if __name__ =="__main__":
    main()



