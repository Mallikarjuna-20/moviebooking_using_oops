class theater:
    def __init__(self, name, movies_list):
        self.name = name
        self.movies_list = movies_list


class location:
    def __init__(self, name, theater_list):
        self.name = name
        self.theater_list = theater_list


class customer:
    def __init__(self, name, ph_no):
        self.name = name
        self.ph_no = ph_no


name = input("Enter your name: ")
ph_no = input("Enter your phone number: ")


pvr_movies = {"1." "jayam": 200, "2.""om": 150}
arjun_movies = {"1.""sakthi": 200,"2." "raaka": 150}
sandhya_movies = {"1.""rudra": 200, "2." "svsc": 150}
sudarshan_movies = {"1.""f2": 200, "2.""djtillu": 150}
venkateswara_movies={"1.""alavaikuntapuram":200,"2.""akhanda":150}
srirama_movies={"1.""uppena":100,"2.""nintyml":70}
srinivas_movies={"1.""daku":200,"2.""gamechanger":100}
sailaja_movies={"1.""arya2":150,"2.""devara":190}
alankar_movies={"1.""pokiri":100,"2.""rajasab":90}


hyd_theaters = {
    "1": theater("pvr", pvr_movies),
    "2": theater("arjun", arjun_movies),
    "3": theater("sandhya", sandhya_movies),
    "4": theater("sudarshan", sudarshan_movies)
}

mcl_theaters = {
    "1": theater("venkateswar", venkateswara_movies),
    "2": theater("srirama", srirama_movies),
    "4": theater("srinivasa", srinivas_movies)
}

bzw_theaters = {
    "1": theater("sailaja", sailaja_movies),
    "2": theater("alankar", alankar_movies),
}

print("1. HYD  2. MCL  3. BZW")
selected_location = input("Choose location(1 or 2 or 3): ")

match selected_location:
    case "1":
        Location = location("HYD", hyd_theaters)
    case "2":
        Location = location("MCL", mcl_theaters)
    case "3":
        Location = location("BZW", bzw_theaters)
    case _:
        print("Invalid location")
        exit()

print("\nAvailable Theaters:")
for key, value in Location.theater_list.items():
    print(f"{key}. {value.name}")

# Theater selection
selected_theater = input("Choose your theater: ")

if selected_theater in Location.theater_list:
    Theater = Location.theater_list[selected_theater]
    print("\nSelected Theater:", Theater.name)

    print("Available Movies:")
    for movie, price in Theater.movies_list.items():
        print(f"{movie} - ₹{price}")


movie_choice = int(input("\nChoose your movie(1 or 2): "))

movie_list = list(Theater.movies_list.items())

if 1 <= movie_choice <= len(movie_list):
    selected_movie, price = movie_list[movie_choice - 1]

    
    tickets = int(input("Enter number of tickets: "))

    total_price = tickets * price


    print("\n----- BOOKING SUMMARY -----")
    print("Customer Name :", name)
    print("Phone Number  :", ph_no)
    print("Location      :", Location.name)
    print("Theater       :", Theater.name)
    print("Movie         :", selected_movie)
    print("Ticket Count  :", tickets)
    print("Price per Ticket : ₹", price)
    print("Total Price   : ₹", total_price)
    print("--------------------------")

else:
    print("Invalid movie selection")