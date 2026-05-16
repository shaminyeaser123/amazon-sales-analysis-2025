import pandas as pd
from pathlib import Path
main_file=Path(__file__).parent.parent
file=main_file / "Dataset" / "amazon_products_sales_data_cleaned.csv"
data=pd.read_csv(file)
print(data.columns)

def top_20_highest_rating_product():
    highest_rating=(data.sort_values(by=["product_rating","total_reviews"],ascending=False)).head(20)
    return highest_rating

def best_selling_product():
    best_selling=data[data["purchased_last_month"]==(data["purchased_last_month"]).max()]
    sorted_values=best_selling.sort_values(by="product_rating",ascending=False).head(10)
    return sorted_values

def filter_system(product_name):
    transform=data["product_title"].str.lower()
    product=set([x for x in data["product_title"] if product_name in x.lower()])
    for n in product:
        print(n)
        print()

class Discussion:
    def to_open_a_store(self):
        print("If You Want to Open a Store This Suggestion is For you :")
        print("\nAccording to report these are best selling product in 2025 :")
        print(best_selling_product())
        print("\nSo if you want,you choice anything from this report")
    def discount_percentage(self,produuct_category):
        category=data[data["product_category"].str.lower()==produuct_category] 
        discount=category.sort_values(by="discount_percentage",ascending=False)
        if discount.iloc[0]["discount_percentage"]:
            print(f"In your product catagory highest discount percentage is {discount.iloc[0]['discount_percentage']} and lowest percentage is {discount.iloc[-1]['discount_percentage']}")
            print(f"\n So we suggest {float(data["discount_percentage"].mean())+1.5} discount percentage")
        else:
            print(f"In your product catagory highest discount percentage is {discount.iloc[0]['discount_percentage']} and lowest percentage is 0")
            print(f"\n So we suggest {float(data['discount_percentage'].mean())+1.5} discount percentage")
       



