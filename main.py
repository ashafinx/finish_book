from datetime import datetime, timedelta

now = datetime.now().date()
due_date_ask = input("When is your due date? (Type in 'DD/MM/YYYY'): ")
due_date = datetime.strptime(due_date_ask, "%d/%m/%Y").date()
day_count = 0

while now != due_date:
    day_count += 1
    update_date = now + timedelta(days=1)
    now = update_date

page_amount = int(input("How many pages does the book have?: "))
current_page = int(input("What is your current page?: "))
page_left = page_amount - current_page
read_per_day = round(page_left / day_count)

if read_per_day == 0:
    read_per_day = 1

page_or_pages = "page"
day_or_days = "day"

if page_left > 1:
    page_or_pages = "pages"

if day_count > 1:
    day_or_days = "days"


print(f"\nYou have {day_count} {day_or_days} left.\nAlso, there are {page_left} {page_or_pages} you haven't read."
      f"\nIf you want to finish the book before {due_date.strftime('%d/%m/%Y')}, "
      f"you have to read at least {read_per_day} {page_or_pages} per day.")

print("Come on Shaf!")