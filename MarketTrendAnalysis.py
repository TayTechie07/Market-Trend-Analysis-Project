class Market():
#Adding Attributes
    def __init__(self):
        self.sales = []
        self.catagories = set()
    
#Adding Methods

    #Add a Sale
    def add_sale(self, product, category, amount): 
        sale = {"Product": product,
                "Category": category, 
                "Amount": amount
            }
        self.sales.append(sale)         
        self.catagories.add(category)  

    #Display all sales
    def show_sales(self): 
        if not self.sales:
            print("No Sales yet!")
        else:
            for sale in self.sales:
                print(f"Product: {sale['Product']}, Category: {sale['Category']}, Amount: {sale['Amount']}")

    #Show catagory-wise total and best performing catagory
    def analyze_trends(self): 
       
        if not self.sales:
            print("No sales yet!")
            return

        totals = {} 

        for sale in self.sales:
            category = sale['Category']
            amount = sale['Amount']

            if category in totals:
                totals[category] += amount  
            else:
                totals[category] = amount   

        print("\nCategory-wise totals:")
        for cat, total in totals.items():
            print(f"{cat} =  {total}")

        best_category = max(totals, key=totals.get)
        print(f"\nBest Performing Category= {best_category} with total {totals[best_category]}")

    #Showing Unique Categories using sets
    def show_unique_catagories(self):   
        print("Unique Catagories: ", self.catagories)

# ///////////////////////////////////////////////////////////////////////////////////////////////////

#menu to display options
def menu():
    print("1: Add Sales!!")
    print("2: Show Sales!!")
    print("3: Analyze Market Trends!!")
    print("4: Show Unique Catagories!!")
    print("5: Exit!!")
    print("\n")

#run_market_system to run all functions of class using its object
def run_market_system():
    market_obj = Market()
    while True:
        menu()
        choice = int(input("Enter Numbers from 1-5: "))

        if choice == 1:
            product = input("Enter the product name: ")
            category = input("Enter the category name: ")
            amount = float(input("Enter the amount name: "))
            print("\n")
            market_obj.add_sale(product, category, amount)

        elif choice == 2:
            market_obj.show_sales()
            print("\n")

        elif choice == 3:
            market_obj.analyze_trends()
            print("\n")

        elif choice == 4:
            market_obj.show_unique_catagories()
            print("\n")
        
        elif choice == 5:
            print("Exiting the loop!!")
            break
        else:
            print("Invalid Choice!!")
            print("Choose a number in a range 1-5")

run_market_system()


