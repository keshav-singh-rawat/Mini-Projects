import datetime
from datetime import datetime, date

# Current date
today = date.today()
curr_year = today.year
curr_month = today.month
curr_day = today.day

#Greetings
print("Hello you stupid user!!")
print("Let me calculate your age and next birthday for you")

#User Birth Date
while True:
    try:
        birth_year = int(input("Enter your year of birth (e.g., 2026): "))
        birth_month = int(input("Enter your month of birth (1-12): "))
        birth_day = int(input("Enter your day of birth (1-31): "))
        birth_date = date(birth_year, birth_month, birth_day)
        break
    except ValueError as e:
        print(f"Error: {e}. Please try again with valid numbers and date.")
        print("Don't try to be smart,")
        print("That's why i said you dumb")

#current year set
curr_byear=curr_year
curr_bmonth=birth_month
curr_bday=birth_day
curr_bdate = date(curr_byear, curr_bmonth, curr_bday)

#next year set
next_byear=curr_year+1
next_bmonth=birth_month
next_bday=birth_day
next_bdate = date(next_byear, next_bmonth, next_bday)


#User Age
if (today>birth_date):
    if(curr_month>birth_month): #Birthday Will come next Year
        print(f"You are {curr_year-birth_year} Years old")
        print(f"Your next Birthday will come in {next_bdate-today} days")
    elif(curr_month<birth_month): #Birthday Will come This Year
        print(f"You are {curr_year-birth_year-1} Years old")
        print(f"Your next Birthday will come in {curr_bdate-today} days")
    else: 
        if(curr_day>birth_day): #Birthday Will come next Year
            print(f"You are {curr_year-birth_year} Years old")
            print(f"Your next Birthday will come in {next_bdate-today} days")
        elif(curr_day<birth_day): #Birthday Will come This Year
            print(f"You are {curr_year-birth_year-1} Years old")
            print(f"Your next Birthday will come in {curr_bdate-today} days")
        else: #Birthday Will come next year
            print(f"You are {curr_year-birth_year} Years old")
            print("Your Birthday is Today")
            print(f"Your next Birthday will come in {next_bdate-today} days")
elif(today<birth_date):
    print("You are not born yet")
    print("That's the damn reason i said you dumb")
else:
    print("Congratulation, Welcome to Planet Earth")
    print("You better leave this planet fast, useless planet")