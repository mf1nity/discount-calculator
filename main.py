

def discount_calculator():
    #first we are going to have te computer ask the user for the amount of their purchase
    purchase = float(input("please enter the amount of your purchase: "))
    #set the discount variable
    discount = purchase - (purchase * 0.1)
    #start if else sequences for the problem
    if purchase >= 100:
        print(f"you have received a 10 percent discount)")
        print(f"your total price now is {discount:.2f}")
    elif purchase < 100:
        print(f"your price is {purchase:.2f}")
    print("thank you and have a wonderful day!")


discount_calculator()
