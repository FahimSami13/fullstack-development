TOTAL_TICKETS = 100

# Running totals: these live outside the menu loop, so they survive each choice
booked = {"general": 0, "student": 0, "child": 0}
costs = {"general": 0, "student": 0, "child": 0}


def record_booking(cat, num, price):
    """Save one booking. Return True if saved, False if not enough seats are left."""
    # TODO(human)
    pass


class BusTicket:
    def __init__(self, category, num_tickets):
        self.category = category
        self.num_tickets = num_tickets
        
    def book_ticket():
        try:
            cat = input("Enter the category of ticket (General/ Student/ Child): ")
            if cat.lower() not in ["general", "student", "child"]:
                print("Invalid category. Please enter a valid category.")
                return book_ticket()
            num = int(input("Enter the number of tickets you want to book: "))
            if num <= 0:
                print("Invalid number of tickets. Please enter a positive value.")
                return book_ticket()
            elif num > 100:
                print("You cannot book more than 100 tickets at once.")
                return book_ticket()
            else:
                return num, cat
            
    def left_ticket(num):
        Total_ticket = 100
        return Total_ticket - num

    def today_ticket(num):
        sold_ticket = num
        return sold_ticket
    
    def calculate_total_price(num, cat, ticket_prices, total_price):
        ticket_prices = 800
        if cat.lower() == "General":
            total_price = num * ticket_prices
        elif cat.lower() == "Student":
            total_price = num*(ticket_prices * 0.2)
        elif cat.lower() == "Child":
            total_price = num*(ticket_prices * 0.5)
        elif num >= 5:
            total_price = (num*ticket_prices) - 100
        else:
            total_price = num * ticket_prices
        return total_price
        

    def exit():
        pass
        
    print("Welcome to the Bus Ticket Counter!")
    print("1. Book Ticket")
    print("2. Check Left Tickets")
    print("3. Check Today's Sold Tickets")
    print("4. Exit")
    
    while True:
        try:
            choice = int(input("Enter your choice (1-4): "))
            if choice < 1 or choice > 4:
                print("Invalid choice. Please enter a number between 1 and 4.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        
        if choice == 1:
            num, cat = book_ticket()
            ticket_prices = 800
            total_price = calculate_total_price(num, cat, ticket_prices, 0)
            print(f"You have booked {num} {cat} tickets.")
        elif choice == 2:
            num = int(input("Enter the number of tickets you want to check: "))
            left = left_ticket(num)
            print(f"Tickets left: {left}")
        elif choice == 3:
            sold = today_ticket()
            print(f"Tickets sold today: {sold}")
        elif choice == 4:
            exit()
            print(f"You have booked your tickets successfully.\nYour total price is: {total_price}\nYour tickets will be sent to your registered email address.\nHave a safe journey!")
            break