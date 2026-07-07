# Mini Project:Food Delivery
print("Welcome To Rutuja's Food Delivery Service")
print("Please select the food item you want to order:")
print("1. Pizza")
print("2. Burger")
print("3. Pasta")
print("4. Sandwich")
print("5. Coffee")

orderName = ""
orderPrice = 0
qty = 0
totalPrice = 0
gst=0
serviceCharge=0
deliveryCharge=0
ch = int(input("Enter your choice (1-5): "))
if ch == 1:
    orderName = "Pizza"
    orderPrice = 250
    qty=int(input("Enter quantity: "))
    totalPrice = orderPrice * qty
    gst=18
    serviceCharge=30
    deliveryCharge=50
    totalPrice=totalPrice+gst+serviceCharge+deliveryCharge

if ch==2:
    orderName="Burger"
    orderPrice=150
    qty=int(input("Enter quantity:"))
    totalPrice=orderPrice*qty
    gst=18
    serviceCharge=30
    deliveryCharge=50
    totalPrice=totalPrice+gst+serviceCharge+deliveryCharge
if ch==3:
    orderName="Pasta"
    orderPrice=200
    qty=int(input("Enter quantity:"))
    totalPrice=orderPrice*qty
    gst=18
    serviceCharge=30
    deliveryCharge=50
    totalPrice=totalPrice+gst+serviceCharge+deliveryCharge
if ch==4:
    orderName="Sandwich"
    orderPrice=100
    qty=int(input("Enter quantity:"))
    totalPrice=orderPrice*qty
    gst=18
    serviceCharge=30
    deliveryCharge=50
    totalPrice=totalPrice+gst+serviceCharge+deliveryCharge
if ch==5:
    orderName="Coffee"
    orderPrice=50
    qty=int(input("Enter quantity:"))
    totalPrice=orderPrice*qty
    gst=18
    serviceCharge=30
    deliveryCharge=50
    totalPrice=totalPrice+gst+serviceCharge+deliveryCharge

print("==================Reciept==================")
print("Food Item       :", orderName)
print("Price           :", orderPrice)
print("Quantity        :", qty)
print("GST             :", gst)
print("Service Charge  :", serviceCharge)
print("Delivery Charge :", deliveryCharge)
print("Total Price     :", totalPrice)  
print("=========Order Placed Successfully!=========")         
