#Mini management system

store_name="================Raves Trend Style=====================\n"

#task 1
products=["Adidas Sneakers",
         "Puma Trainers",
         "Nike slides",
         "Jordan Shoes",
         "Loafers"]

prices=[30000,50000,20000,45000,25000]
quanties=[5,4,6,2,8]

print(store_name)
print("="*45)
print("            WELCOME TO RAVE'STORE")
print("="*45)


#task 2 manage inventory
#1display all product
print("We Sell Footwears[Unisex]")


for i in range(len(products)):
    print(products[i],prices[i],quanties[i],"pairs")

#add a product using append()
#products.append("Canvas shoes")
#prices.append(22000,)
#quanties.append(9,)
3#    print(products[i],"size:40-45,",prices[i],quanties[i],"pairs")

#add product using extend()
#products.extend("Timber land")
#prices.extend('40000')
#quanties.extend('4')
#for i in range(len(products)):
   # print(products[i],"size:40-45,",prices[i],quanties[i],"pairs")
    

#products.insert(2,"Ankle boot")
#print(products)


#remove a products
#remove_product=products.index("Canvas shoes")
#products.remove("Canvas shoes")
#prices.pop(remove_product)
#quanties.pop(remove_product)

print("="*45)
print("             PRODUCT CHECK    ")  
print("="*45)

print("First Products:",products[0])
print("Last Product",products[-1])
print("First Three Products",products[3])

total_products=len(products)
print("Total products:",total_products)

Highest_prices="Puma trainers",max(prices)
Lowest_prices=("Nike slides:",min(prices))

print("Most Expensive Products:",Highest_prices)
print("Cheapest product:=",Lowest_prices)


print("\n")


#sort method
products=["Adidas Sneakers",
         "Puma Trainers",
         "Nike slides",
         "Jordan Shoes",
         "Loafers"]
#products.sort()
#print("1,Sort:",products)

#reverse method
#products.reverse()
#print("2,Revere:",products)

#copy method
#copied_list=products
#print("3 Copy",copied_list)
#print(copied_list)

#clear method
#opied_list.clear()
###print(copied_list)

print("\n")

print( "="*45)
print("BUSINESS INFORMATION:")
print( "="*45)
store_info="Raves trend style","lagos and Abeokuta","Deals in Unisex Footwears","We deliver anyywhere around the country"


#display entire tuple
print("Store name:",store_info[0])
print("Location:",store_info[1])
print(store_info[2])
print(store_info[3])

#use count method 
#print("lagos appears",store_info.count("lagos and Abeokuta"),"times")
#use index method
#print("position of lagos",store_info.index("lagos and Abeokuta"))

#task 6:generate inventory report
print("\n")
print("                  RAVE'S TREND STYLE")

print("                    STORE REPORT   ")
print("-"*62)
print("{:<15}{:>15}{:>22}".format("PRODUCTS","PRICES","QUANTITY"))
print("-"*62)
for i in range(len(products)):
    print("{:<15}{:>15}{:>22}").format(products[i],prices[i],quanties[i])
    print("-"*62)

print("Total Number Of products:5")

print("Highest product price:N",Highest_prices)

print("Cheapest Product Prices:",Lowest_prices)

total_product_value= prices[0] + prices[1]+prices[2]+prices[3]+prices[4]
print("TOTAL PRODUCTS VALUE:N",total_product_value)



print("==========THANKS FOR SHOPPING WITH US=============")
