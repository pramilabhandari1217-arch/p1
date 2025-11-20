def read_products(filename):
    products = []  # List to store product dictionaries

    file = open(filename, "r")  # Opens the file in read mode

    # Directly loop through each line in the file using readlines()
    for line in file.readlines():
        # Strip whitespace and split by commas
        parts = line.strip().split(',')

        # Checks that the line contains exactly 5 elements
        if len(parts) == 5:
            product_name = parts[0].strip()         # Product name
            brand = parts[1].strip()                # Brand name
            quantity = int(parts[2].strip())        # Quantity in stock
            cost_price = float(parts[3].strip())    # Cost price
            country = parts[4].strip()              # Country of origin

            selling_price = cost_price * 2  # Apply 200% markup

            # Creates a dictionary to hold product details
            product = {
                'name': product_name,
                'brand': brand,
                'quantity': quantity,
                'cost_price': cost_price,
                'selling_price': selling_price,
                'country': country
            }

            # Add the product dictionary to the list
            products.append(product)

    file.close()  # Close the file after reading
    return products  # Return the list of products

# Function to display the products nicely
def display_product(products):
    print("Available Products:\n")  # Heading

    for product in products:  # Loop through each product
        print("Name:", product['name'])
        print("Brand:", product['brand'])
        print("Quantity in stock:", product['quantity'])
        print("Selling Price: ₹", product['selling_price']) 
        print("Country of Origin:", product['country'])
        print("----------------------------------------")

# Main program
filename = 'products.txt'  # File containing product data
products = read_products(filename)  # Read the file
display_product(products)  # Show products