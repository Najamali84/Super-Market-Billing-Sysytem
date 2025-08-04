

def additem():
    itemName= input("Enter Item Name: ")
    itemprice= int(input("Enter Item Price:"))
    itemQuantity= int(input("Enter Item Quantity:"))
    items={"Name":itemName, "Price":itemprice, "Quant":itemQuantity}
    SuperMarket.append(items)
    print()
    print("Items Added Successfuly")

def bill():
    useritem=input("Enter Selling Item: ")
    userQuant =int(input("Enter Quantity: "))
    isFound=False
    for i in SuperMarket:
        if useritem==i["Name"] and userQuant <=i["Quant"]: 
           isFound=True
           i["Quant"]=i["Quant"] - userQuant
           print("Remaining Quantity: ",i["Quant"])
           totalBill=i["Price"]*userQuant
           print("Total Bill: ",totalBill)
           break
    if isFound==False:
        print()
        print('Item Quantity not available!')

SuperMarket=[]
while True:
    print("1. Add items")
    print("2. Print")
    print("3. Exit")
    choice=int(input("Enter Choice: "))
    print()

    if choice==1:
        print()
        additem()
        print()
    elif choice==2:
        print()
        bill()
        print()
    elif choice==3:
        print()
        print("Good Bye. Thank your for shopping. Have a nice day!")
        break
        print()
    else:
        print()
        print("Invalid Input")
        print()
