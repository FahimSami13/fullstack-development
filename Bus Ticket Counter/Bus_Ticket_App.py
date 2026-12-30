import sys

total_tickets = 40
total_revenue = 0
ticket_sold = 0

def calculate_total_price(num, cat, ticket_prices = 800):
    if cat.lower() == "student":
        total_price = num*(ticket_prices * 0.8)
    elif cat.lower() == "child":
        total_price = num*(ticket_prices * 0.5)
    else:
        total_price = num * ticket_prices
    if num >= 5:
        total_price -= 100
    return total_price

def revenue_generated(total_earnings):
    global total_revenue
    total_revenue += total_earnings
    return total_revenue

def book_ticket():
    global total_tickets
    while True:
        try:
            cat = input("Enter the category of ticket (General/Student/Child): ")
            if cat.lower() not in ["general", "student", "child"]:
                raise ValueError("Invalid category. Please enter General, Student, or Child.")
            num = int(input("Enter the number of tickets you want to book: "))
            if num <= 0:
                raise ValueError("Invalid number of tickets. Please enter a positive integer.")
            if num > total_tickets:
                raise ValueError(f"Not enough tickets available. Only {total_tickets} tickets left.")
            total_tickets -= num
            return num, cat
        except ValueError as e:
            print(e)
            continue

def sold_ticket(ticket_count):
    global ticket_sold
    ticket_sold += ticket_count
    return ticket_count 

def seats_left():
    return total_tickets
    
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
        number, cat = book_ticket()
        ticket_prices = 800
        total_price = calculate_total_price(number, cat)
        revenue_generated(total_price)
        sold_ticket(number)
        print(f"You have booked {number} {cat} category tickets.")
        print(f"Your total price is: {total_price}")
        
    elif choice == 2:
        print(f"Tickets left for today: {seats_left()}")
      
    elif choice == 3:
        print(f"Tickets sold today: {ticket_sold}")
        print(f"Total revenue generated today: {total_revenue}")

    elif choice == 4:
        sys.exit()
        
    elif choice == 4:
        sys.exit()
        print(f"You have booked your tickets successfully.\nYour total price is: {total_price}\nYour tickets will be sent to your registered email address.\nHave a safe journey!")
        break