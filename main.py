from database import connection
from time import sleep
from colorama import Fore,init

init(autoreset=True)

cursor=connection.cursor()

def showProducts():
    cursor.execute('SELECT * FROM Products')
    rows=cursor.fetchall()
    print("ID. name - price - stock - categoryid")
    for row in rows:
        print(f'{row[0]}. {row[1]} - {row[2]} - {row[3]} - {row[4]}')
    print()

def showCustomers():
    cursor.execute('SELECT * FROM Customers')
    rows=cursor.fetchall()
    print("ID. name - phonenumber")
    for row in rows:
        print(f'{row[0]}. {row[1]} - {row[2]}')
    print()

def showCategories():
    cursor.execute('SELECT * FROM Categories')
    rows=cursor.fetchall()
    print("ID. name")
    for row in rows:
        print(f'{row[0]}. {row[1]}')
    print()
    
def showOrders():
    cursor.execute('SELECT * FROM Orders')
    rows=cursor.fetchall()
    print("ID. Customerid - orderdate - totalamount")
    for row in rows:
        print(f'{row[0]}. {row[1]} - {row[2]} - {row[3]}')
    print()
        
def chooseOption(maxOption):
    option=input(Fore.BLACK+"Choose an option:")
    while not option.isdigit() or not 1<=int(option)<=maxOption:
        option=input(Fore.BLACK+"Choose an option:")
    print()
    return int(option)
    
def chooseOptionToDel():
    Id=input(Fore.BLACK+"Choose an option to delete:")
    while not Id.isdigit():
        Id=input(Fore.BLACK+"Choose an option to delete:")
    Id=int(Id)
    print()
    return Id

def productData(state=""):
    productName=input(f"Enter the {state}product name: ")
    while productName.isdigit():
        productName=input(f"Enter the {state}product name: ")
    price=input(f"Enter the {state}price: ")
    while True:
        try:
            price=float(price)
            break
        except ValueError:
            price=input(f"Enter the {state}price: ")
    stock=input(f"Enter the {state}stock: ")
    while not stock.isdigit():
        stock=input(f"Enter the {state}stock: ")
    stock=int(stock)
    categoryID=input(f"Enter the {state}categoryID: ")
    while not categoryID.isdigit():
        categoryID=input(f"Enter the {state}categoryID: ")
    categoryID=int(categoryID)
    cursor.execute(
        "SELECT ID FROM Categories"
        " WHERE ID=?",
        categoryID
    )
    category = cursor.fetchone()

    while category is None:
        print("Category not found!")
        categoryID=input(f"Enter the {state}categoryID: ")
        while not categoryID.isdigit():
            categoryID=input(f"Enter the {state}categoryID: ")
        categoryID=int(categoryID)

        cursor.execute(
            "SELECT ID FROM Categories"
            " WHERE ID=?",
            categoryID
        )
        category = cursor.fetchone()
    print()
    return productName,price,stock,categoryID

def customerData(state=""):
    customerName = input(f"Enter the {state}customer name: ")
    while customerName.isdigit():
        customerName = input(f"Enter the {state}customer name: ")
    customerPhoneNum=input(f"Enter the {state}customer phone number: ")
    print()
    return customerName, customerPhoneNum

def searchData(name,tableName):
    search=input(f"Enter the {name}: ")
    search=f"%{search}%"
    cursor.execute(
        f"SELECT * FROM {tableName}"
        " WHERE Name LIKE ?",
        search
    )
    rows=cursor.fetchall()
    if not rows:
        print(f"{name} not found!")
        return
    for row in rows:
        if tableName=="Categories":
            print(f"{row[0]}. {row[1]}")
        else:
            print(f"{row[0]}. {row[1]} - {row[2]}")
def searchOrder():
    while True:
        search=input(f"Enter the OrderId:")
        if search.isdigit():
            break
        print("Enter a number!")
    cursor.execute(
        "SELECT * FROM Orders"
        " WHERE ID=?",
        search
    )
    row=cursor.fetchone()
    if row is None:
        print("Order not found!")
        return
    cursor.execute(
        "SELECT Name FROM Customers"
        " WHERE ID=?",
        row[1]
    )
    customerName=cursor.fetchone()
    print(f"{row[0]}. {customerName[0]} - {row[2]} - {row[3]}")
def categoryData(state=""):
    categoryName=input(f"Enter the {state}category Name:")
    while categoryName.isdigit():
        categoryName=input(f"Enter the {state}category Name:")
    print()
    return categoryName
    
while True:
    print(Fore.BLUE+"==== Inventory Management ====\n")
    for line in "1. Products\n2. Customers\n3. Orders\n4. Categories\n5. Exit".split("\n"):
        for char in line:
            print( Fore.CYAN + char,end="")
            sleep(0.05)
        print()
    print()
    sleep(0.5)
    option=chooseOption(5)
    if option==1:
        # Products
        while True:
            print(Fore.BLUE+"==== Products ====\n")
            for line in "1. Show Products\n2. Add Product\n3. Edit Product\n4. Delete Product\n5. Search Product\n6. Back".split("\n"):
                for char in line:
                    print( Fore.CYAN + char,end="")
                    sleep(0.05)
                print()
            print()
            sleep(0.5)
            option=chooseOption(6)
            if option==1:
                # Show Products
                showProducts()
            elif option==2:
                # Add Product
                productName,price,stock,categoryID=productData()
                cursor.execute(
                    "INSERT INTO Products(Name,Price,Stock,CategoryID)"
                    "VALUES (?,?,?,?)",
                    productName,price,stock,categoryID
                    )
                connection.commit()
                print("The product added successfully!")
                print()
            elif option==3:
                # Edit Product
                showProducts()
                productID=input("Enter productID: ")
                while not productID.isdigit():
                    productID=input("Enter productID: ")
                productID=int(productID)
                cursor.execute(
                    "SELECT ID FROM Products"
                    " WHERE ID=?",
                    productID
                )
                product=cursor.fetchone()
                if product is None:
                    print("Product not found!")
                    continue
                productName,price,stock,categoryID=productData("new ")
                cursor.execute(
                    "UPDATE Products "
                    "SET Name=?,Price=?,Stock=?,CategoryID=? "
                    "Where ID=?",
                    productName,price,stock,categoryID,productID
                )
                connection.commit()
                print()
                print("The Product edited successfully!")
            elif option==4:
                # Delete Product
                showProducts()
                Id=chooseOptionToDel()
                cursor.execute(
                    "SELECT ID FROM Products"
                    " WHERE ID=?",
                    Id
                )
                product = cursor.fetchone()

                if product is None:
                    print("Product not found!")
                    continue
                cursor.execute(
                    "SELECT COUNT(*) FROM orderItems"
                    " WHERE productID = ?",
                    Id
                )
                count=cursor.fetchone()[0]
                if count>0:
                    print("The product can't be deleted because it is used in an order.")
                else:
                    cursor.execute(
                        "DELETE FROM Products"
                        " WHERE ID = ?",
                        Id
                    )
                    connection.commit()
                    print("The product was deleted successfully!")
                    print()
                print()
            elif option==5:
                # Search Product
                searchData("product","Products")
            elif option==6:
                # Back
                break
    elif option==2:
        # Customers
        while True:
            print(Fore.BLUE+"==== Customers ====\n")
            for line in "1. Show Customers\n2. Add Customer\n3. Edit Customer\n4. Delete Customer\n5. Search Customer\n6. Back".split("\n"):
                for char in line:
                    print( Fore.CYAN + char,end="")
                    sleep(0.05)
                print()
            print()
            sleep(0.5)
            option=chooseOption(6)
            if option==1:
                # Show Customers
                showCustomers()
                print()
            elif option==2:
                # Add Customer
                customerName,customerPhoneNum=customerData()
                cursor.execute(
                    "INSERT INTO Customers(Name,Phone)"
                    " VALUES (?,?)",
                    customerName,customerPhoneNum
                )
                connection.commit()
                print("The customer added successfully!")
                print()
            elif option==3:
                # Edit Customer
                showCustomers()
                customerID=input("Enter customerID: ")
                while not customerID.isdigit():
                    customerID=input("Enter customerID: ")
                customerID=int(customerID)
                cursor.execute(
                    "SELECT ID FROM Customers"
                    " WHERE ID=?",
                    customerID
                )
                customer=cursor.fetchone()
                if customer is None:
                    print("Customer not found!")
                    continue
                customerName,customerPhoneNum=customerData("new ")
                cursor.execute(
                    "UPDATE Customers"
                    " SET Name=?, Phone=?"
                    " WHERE ID=?",
                    customerName,customerPhoneNum,customerID
                    )
                connection.commit()
                print("The customer changed successfully!")
                print()
            elif option==4:
                # Delete Customer
                showCustomers()
                Id=chooseOptionToDel()
                cursor.execute(
                    "SELECT ID FROM Customers"
                    " WHERE ID=?",
                    Id
                )
                row=cursor.fetchone()
                if row is None:
                    print("Customer not found!")
                    continue
                cursor.execute(
                    "SELECT COUNT(*) FROM Orders"
                    " WHERE CustomerID=?",
                    Id
                )
                count=cursor.fetchone()
                if count[0]>0:
                    print("The customer can't be deleted because it is used in an order.")
                else:
                    cursor.execute(
                        "DELETE FROM Customers"
                        " WHERE ID=?",
                        Id
                    )
                    connection.commit()
                    print("The customer was deleted successfully!")
                    print()
            elif option==5:
                # Search Customer
                searchData("customer","Customers")
            elif option==6:
                break
    elif option==3:
        # Orders
        while True:
            print(Fore.BLUE+"==== Orders ====\n")
            for line in "1. Show Orders\n2. Add Order\n3. Edit Order\n4. Delete Order\n5. Search Order\n6. Back".split("\n"):
                for char in line:
                    print( Fore.CYAN + char,end="")
                    sleep(0.05)
                print()
            print()
            sleep(0.5)
            option=chooseOption(6)
            if option==1:
                # Show Orders
                showOrders()
            elif option==2:
                # Add Order
                showCustomers()
                customerID=input("Enter customerID: ")
                while not customerID.isdigit():
                    customerID=input("Enter customerID: ")
                customerID=int(customerID)
                print()
                cursor.execute(
                    "SELECT ID FROM Customers"
                    " WHERE ID=?",
                    customerID
                )
                customer=cursor.fetchone()
                if customer is None:
                    print("Customer not found!")
                    continue
                totalAmount=0
                orderItems=[]
                while True:
                    showProducts()
                    productID=input("Enter productID: ")
                    while not productID.isdigit():
                        productID=input("Enter productID: ")
                    productID=int(productID)
                    print()
                    cursor.execute(
                        "SELECT Stock,Price FROM Products"
                        " WHERE ID=?",
                        productID
                    )
                    product=cursor.fetchone()
                    if product is None:
                        print("Product not found!")
                        continue
                    while True:
                        try:
                            quantity=int(input("Enter the quantity: "))
                            if quantity <= 0:
                                print(
                                    "The quantity must be greater than zero."
                                )
                            elif quantity > product[0]:
                                print(
                                    f"Not enough stock. "
                                    f"(Available stock: {product[0]})"
                                )
                            else:
                                break
                        except ValueError:
                            print("The quantity is not valid!")
                    orderItems.append(
                        (productID, quantity, product[1])
                    )
                    totalAmount += product[1] * quantity
                    while True:
                        anotherProduct=input(
                            "Do you want to buy another product?"
                            "(answer with yes/no): "
                        ).lower().strip()
                        if anotherProduct == "yes":
                           break
                        elif anotherProduct == "no":
                           break
                        else:
                           print("Please enter yes or no.")
                    if anotherProduct == "no":
                       break
                cursor.execute(
                    "INSERT INTO Orders(CustomerID,OrderDate,TotalAmount)"
                    " OUTPUT INSERTED.ID"
                    " VALUES (?,GETDATE(),?)",
                    customerID,
                    totalAmount
                )
                orderId=cursor.fetchone()[0]
                for productID, quantity, price in orderItems:
                    cursor.execute(
                       "INSERT INTO OrderItems"
                       "(OrderID,ProductID,Quantity,Price)"
                       " VALUES (?,?,?,?)",
                       orderId,
                       productID,
                       quantity,
                       price
                    )
                    cursor.execute(
                       "UPDATE Products"
                       " SET Stock = Stock - ?"
                       " WHERE ID=?",
                       quantity,
                       productID
                   )
                connection.commit()
                print("The order added successfully!")
            elif option==3:
                # Edit Order
                showOrders()
                orderID=input("Enter an orderid:")
                while not orderID.isdigit():
                    orderID=input("Enter an orderid:")
                orderID=int(orderID)
                cursor.execute(
                    "SELECT ID FROM Orders"
                    " WHERE ID=?",
                    orderID
                )
                order=cursor.fetchone()
                if order is None:
                    print("Order not found!")
                    continue
                cursor.execute(
                    "SELECT * FROM OrderItems"
                    " WHERE orderID = ?",
                    orderID
                    )
                rows=cursor.fetchall()
                if not rows :
                    print("Order not found!")
                    continue
                print("ItemID. OrderID - ProductID - Quantity - Price")
                for row in rows:
                    print(f"{row[0]}. {row[1]} - {row[2]} - {row[3]} - {row[4]}")
                itemID=input("Choose an itemID:")
                while not itemID.isdigit():
                    itemID=input("Choose an itemID:")
                itemID=int(itemID)
                cursor.execute(
                    "SELECT * FROM OrderItems"
                    " WHERE ID=? AND OrderID=?",
                    itemID,orderID
                    
                )
                rows=cursor.fetchall()
                if not rows:
                    print("There is no item to show!")
                    continue
                productID=rows[0][2]
                cursor.execute(
                    "SELECT Stock,Price FROM Products"
                    " WHERE ID=?",
                    productID
                )
                result=cursor.fetchone()
                primaryQuantity=result[0]
                oldQuantity=rows[0][3]
                maxQuantity=primaryQuantity+oldQuantity
                newQuantity=input(f"Enter new quantity:(stock:{maxQuantity})")
                while not newQuantity.isdigit():
                    newQuantity=input(f"Enter new quantity:(stock:{maxQuantity})")
                newQuantity=int(newQuantity)
                while newQuantity<=0 or newQuantity > maxQuantity:
                    newQuantity=input(f"Enter new quantity:(maximum:{maxQuantity})")
                    while not newQuantity.isdigit():
                        newQuantity=input(f"Enter new quantity:(maximum:{maxQuantity})")
                    newQuantity=int(newQuantity)
                difference=newQuantity-oldQuantity
                if difference>0:
                    cursor.execute(
                        "UPDATE Products"
                        " SET Stock=Stock-?"
                        " WHERE ID=?",
                        difference,productID
                    )
                elif difference<0:
                    cursor.execute(
                        "UPDATE Products"
                        " SET Stock=Stock+?"
                        " WHERE ID=?",
                        -difference,productID
                    )   
                cursor.execute(
                    "UPDATE OrderItems"
                    " SET Quantity=?"
                    " WHERE ID=? AND OrderID=?",
                    newQuantity,itemID,orderID
                )
                cursor.execute(
                    "SELECT SUM(Quantity * Price) FROM OrderItems"
                    " WHERE OrderID=?",
                    orderID
                )
                newTotal=cursor.fetchone()[0]
                cursor.execute(
                    "UPDATE Orders"
                    " SET TotalAmount=?"
                    " WHERE ID=?",
                    newTotal,orderID
                )
                connection.commit()
                print()
                print("The order changed successfully!")
            elif option==4:
                # Delete Order
                showOrders()
                Id=chooseOptionToDel()
                cursor.execute(
                    "SELECT ID FROM Orders"
                    " WHERE ID=?",
                    Id
                )
                order=cursor.fetchone()

                if order is None:
                    print("Order not found!")
                    continue
                cursor.execute(
                    "SELECT ProductID,Quantity FROM OrderItems"
                    " WHERE OrderID=?",
                    Id
                )
                rows=cursor.fetchall()
                if not rows:
                    print("There is no Order")
                    continue
                for row in rows:
                    cursor.execute(
                        "UPDATE Products"
                        " SET Stock=Stock+?"
                        " WHERE ID=?",
                        row[1],row[0]
                    )
                cursor.execute(
                    "DELETE FROM OrderItems"
                    " WHERE OrderID=?",
                    Id
                )
                cursor.execute(
                    "DELETE FROM Orders"
                    " WHERE ID=?",
                    Id
                )
                connection.commit()
                print("The order was deleted successfully!")
            elif option==5:
                # Search Order
                searchOrder()
            elif option==6:
                # Back
                break
        
    elif option==4:
        # Categories
       while True:
            print(Fore.BLUE+"==== Categories ====\n")
            for line in "1. Show Categories\n2. Add Category\n3. Edit Category\n4. Delete Category\n5. Search Category\n6. Back".split("\n"):
                for char in line:
                    print( Fore.CYAN + char,end="")
                    sleep(0.05)
                print()
            print()
            sleep(0.5)
            option=chooseOption(6)
            if option==1:
                # Show Categories
                showCategories()
            elif option==2:
                # Add Category
                categoryName=categoryData()
                cursor.execute(
                    "INSERT INTO Categories(Name)"
                    " Values (?)",
                    categoryName
                )
                connection.commit()
                print("The category added successfully!")
                print()
            elif option==3:
                # Edit Category
                showCategories()
                categoryID=input("Enter categoryID:")
                while not categoryID.isdigit():
                    categoryID=input("Enter categoryID:")
                categoryID=int(categoryID)
                cursor.execute(
                    "SELECT ID FROM Categories"
                    " WHERE ID=?",
                    categoryID
                )
                category = cursor.fetchone()

                if category is None:
                    print("Category not found!")
                    continue
                categoryName=categoryData("new ")
                cursor.execute(
                    "UPDATE Categories"
                    " SET Name=?"
                    " WHERE ID=?",
                    categoryName,categoryID
                )
                connection.commit()
                print("The category changed successfully!")
                print()
            elif option==4:
                # Delete Category
                showCategories()
                Id=chooseOptionToDel()
                cursor.execute(
                    "SELECT ID FROM Categories"
                    " WHERE ID=?",
                    Id
                )
                row=cursor.fetchone()
                if row is None:
                    print("Category not found!")
                    continue
                cursor.execute(
                    "SELECT COUNT(*) FROM Products"
                    " WHERE CategoryID=?",
                    Id
                )
                count=cursor.fetchone()
                if count[0]>0:
                    print("The category can't be deleted because it is used for a product")
                else:
                    cursor.execute(
                        "DELETE FROM Categories"
                        " WHERE ID=?",
                        Id
                    )
                    connection.commit()
                    print("The category was deleted successfully!")
                    print()
            elif option==5:
                # Search Category
                searchData("category","Categories")
            elif option==6:
                break
    elif option==5:
        # Exit
        break
    

