
from pyscript import display
restaurant_name = "ZoCaf"
owner_name = "Enzo Villegas"
year_established = 2023
popular_item_price = 350.00
has_delivery = True  
product_names = ["Nan Tea", "Caramel Macchiato", "Red Velvet Cake"]
business_hours = "11:00 AM - 10:00 PM"
menu_prices = {
    "Nan Tea": 85.00,
    "Caramel Macchiato": 99.99,
    "Red Velvet Cake": 350.00,
    "Iced Tea": 70.00,
    "Sparkling Water": 40.00
}
common_allergens = ["Gluten", "Dairy", "Eggs"]
tax_rate = 0.14



display(f" Restaurant: {restaurant_name}")
display(f" Owner: {owner_name}")
display(f" Established: {year_established}")
display(f" Business Hours: {business_hours}")
display(f" Best Seller Price: ₱{popular_item_price}")
display(f" Delivery Available: {has_delivery}")
display(f" Menu: {menu_prices}")
