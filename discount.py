price=int(input("Enter Your  ProductPrice:-"))
if price>10000:
    print("Discountnis 10%..")
    discount=price*0.10
    price-=discount
    print("Your Product Price After Discount:-",price)
elif price>5000:
    print("Discount is 5%...")
    discount=price*0.05
    price-=discount
    print("Your Product Price After Discount:-",price)
elif price>1000:
    print("Discountis2%...")
    discount=price*0.02
    price-=discount
    print("Your Product Price After Discount:-",price)
else:
    print("No Discount Available")
    print("Your Product Price is:-",price)