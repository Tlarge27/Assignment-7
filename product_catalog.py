from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.
from product_data import products

print(products)


# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
response = ""
while response != "N":
    print("Input a preference:")
    preference = input().strip()
    if preference:
        customer_preferences.append(preference.lower())

    response = input("Do you want to add another preference? (Y/N): ").upper()

  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.

customer_preferences = set(customer_preferences)

# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []

for product in products:
    converted_products.append({
        "name": product["name"],
        "tags": set(tag.lower() for tag in product["tags"])
    })

# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    return len(product_tags & customer_tags)




# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    recommendations = []
    for product in products:
        matches = count_matches(product["tags"], customer_tags)
        if matches > 0:
            recommendations.append((product["name"], matches))
    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations



# TODO: Step 7 - Call your function and print the results
print("\nRecommended Products:")
if recommendations:
    for name, count in recommendations:
        print(f"- {name} ({count} match(es))")
else:
    print("No products match your preferences.")



# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?

#  In this assingment I used sets and lists to compare the data in my product cataglog to that of the data the user enters. 
#  I store the data thats entered by the user and then it's compared against my list of products. This will create a list of items that meet the descriptions of both the 
#  users inquiry and in my data set. I used lists to store the preferences because they're easy to add and organize. After that sets are used to remove dupes and compare to
#  the product tags. This makes it to where the product with those most matching tags appears first on the list, and items that have the least matching tags appearing last. 
#  Every product is checked using loops to make sure that every item on this list has been checked for every tag that was entered, making sure no items that
#  had a matching tag were missed.



# 2. How might this code change if you had 1000+ products?

#  If i had over a 1,000 products this process would take longer to complete, for the simple reason that there is more data for the sytem to comb through.
#  It would have to compare every product tag one at a time which would slow down the response time.The more preferences that the user
#  would enter the longer it would probably take. This is a scalability issue. A possible solution to this could be placing tags into sets and searching for sets so that instead 
#  of searching through each idividual tag to match it could search through the sets. 
