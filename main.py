import Sales_Analytics as sa
try:
    while True:
        print('''
1.Top 20 Highest Rating Product
2.Best Selling Product
3.Search Product
4.Discussion
5.Break''')
        inp=input("Enter Your Choice :")
        if inp=="1":
            print(sa.top_20_highest_rating_product())
        elif inp=="2":
            print(sa.best_selling_product())
        elif inp=="3":
            product_name=input("Enter Product Name :").lower()
            sa.filter_system(product_name)
        elif inp=="4":
            while True:
                print('''
    1.Product Suggetion
    2.Discount Suggetion
    3.Exit''')
                inp1=input("Enter Your CHoice :")
                obj=sa.Discussion()
                if inp1=="1":
                    obj.to_open_a_store()
                elif inp1=="2":
                    category=input("Enter Product Catagory :").lower()
                    obj.discount_percentage(category)
                elif inp1=="3":
                    break
                else:
                    print("Invalid Choice ")
        elif inp=="5":
            break
        else:
            print("Invalid Choice ")

except ValueError as e:
    print(e)
