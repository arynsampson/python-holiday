# Note: Variable names are self-explanatory, so in-line comments are minimal

travel_options = [
    {
        "city": "Paris",
        "hotel": "Hotel Lumiere",
        "hotel_rate": 220,
        "flight_cost": 780,
        "car_rental_rate": 160
    },
    {
        "city": "New York",
        "hotel": "The Grand Mha",
        "hotel_rate": 310,
        "flight_cost": 650,
        "car_rental_rate": 90
    },
    {
        "city": "Tokyo",
        "hotel": "Shinjuku Cere",
        "hotel_rate": 180,
        "flight_cost": 920,
        "car_rental_rate": 115
    },
    {
        "city": "Cape Town",
        "hotel": "C Point Hotel",
        "hotel_rate": 150,
        "flight_cost": 430,
        "car_rental_rate": 60
    },
    {
        "city": "Rome",
        "hotel": "Hotel Roma",
        "hotel_rate": 200,
        "flight_cost": 710,
        "car_rental_rate": 40
    },
    {
        # If the user enters a custom, the city value below
        # will be set to the users' input and this data will be used
        # for the users' calculations
        "city": "",
        "hotel": "Cape Grace",
        "hotel_rate": 105,
        "flight_cost": 350,
        "car_rental_rate": 50
    }
]


def get_user_city_choice():
    '''Get the data of the chosen city'''
    for option in travel_options:
        if destination_city.lower() == option["city"].lower():
            return option


def get_user_hotel_choice(destination_city):
    '''Get the hotel in the chosen city'''
    for option in travel_options:
        if destination_city.lower() == option["city"].lower():
            return option["hotel"]


def set_user_city_custom_choice(destination_city):
    '''Set custom city choice to the default(last) data item in the list'''
    travel_options[-1]["city"] = destination_city


def calculate_cost_of_hotel_stay(number_of_nights_staying):
    """Calculate total hotel stay cost for the given number of nights"""
    city_choice = get_user_city_choice()
    return city_choice["hotel_rate"] * number_of_nights_staying


def get_cost_of_flight():
    """Get the flight cost for the chosen city"""
    city_choice = get_user_city_choice()
    return city_choice["flight_cost"]


def calculate_cost_of_car_rental(number_of_days_renting_car):
    """Calculate total car rental cost for the given number of days"""
    city_choice = get_user_city_choice()
    return city_choice["car_rental_rate"] * number_of_days_renting_car


def calculate_total_cost_of_holiday(cost_of_hotel, cost_of_flight,
                                    cost_of_car_rental):
    """Calculate total holiday cost for the given data"""
    return cost_of_hotel + cost_of_flight + cost_of_car_rental


print("\nType in your destination city \n")

# Print all of the default options
for option in travel_options:
    if option["city"] == "":
        print("Default data for custom city:\n")

    print(f"City: {option["city"]}")
    print(f"Hotel: {option["hotel"]}")
    print(f"Hotel rate(per night): R{option["hotel_rate"]}")
    print(f"Car rental rate(per day): R{option["car_rental_rate"]}")
    print(f"Flight cost: R{option["flight_cost"]}")
    print("-" * 30 + "\n")

# Get user inputs
destination_city = input("What city are you flying to: ")
number_of_nights_staying = int(
    input("Number of nights you will be staying: "))
number_of_days_renting_car = int(
    input("Number of days you will be hiring the car: "))

# Set custom city
set_user_city_custom_choice(destination_city)

# Hotel name for chosen city
hotel_choice = get_user_hotel_choice(destination_city)

total_cost_of_hotel = calculate_cost_of_hotel_stay(
    number_of_nights_staying)
cost_of_flight = get_cost_of_flight()
total_cost_of_car_rental = calculate_cost_of_car_rental(
    number_of_days_renting_car)
total_cost_of_holiday = calculate_total_cost_of_holiday(
    total_cost_of_hotel, cost_of_flight, total_cost_of_car_rental)

print("\nSTART OF TRIP DETAILS\n")

print(f"{'CITY NAME:':<14} {destination_city.upper():>14}")
print(f"{'HOTEL NAME:':<14} {hotel_choice.upper():>14}")
print(f"{'FLIGHT COST:':<14} {'R' + str(cost_of_flight):>14}")
print(f"{'HOTEL COST:':<14} {'R' + str(total_cost_of_hotel):>14}")
print(f"{'CAR COST:':<14} {'R' + str(total_cost_of_car_rental):>14}")
print(f"{'HOLIDAY TOTAL:':<14} {'R' + str(total_cost_of_holiday):>14}")

print("\nEND OF TRIP DETAILS\n")
