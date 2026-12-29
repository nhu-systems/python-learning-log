from restaurant import Restaurant


restaurant = Restaurant("jalapeño", "mexican", )
restaurant.describe_restaurant()
restaurant.open_restaurant()

print(restaurant.number_served)
restaurant.number_served = 5
print(restaurant.number_served)
restaurant.set_number_served(10)
print(restaurant.number_served)
restaurant.increment_number_served(3)
print(restaurant.number_served)