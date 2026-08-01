import csv

class Vault():
    def __init__(self, galleons, sickles, knuts):
        self.galleons = int(galleons)
        self.sickles = int(sickles)
        self.knuts = int(knuts)

    def __add__(self, add_amount):
        total_galleons = self.galleons + add_amount.galleons
        total_sickles = self.sickles + add_amount.sickles
        total_knuts = self.knuts + add_amount.knuts
        return Vault(total_galleons, total_sickles, total_knuts)

    def __sub__(self, transfer_amount):
        total_galleons = self.galleons - transfer_amount.galleons
        total_sickles = self.sickles - transfer_amount.sickles
        total_knuts = self.knuts - transfer_amount.knuts
        return Vault(total_galleons, total_sickles, total_knuts)
    
    def __lt__(self, transfer_amount):
        total_knuts_1 = (self.galleons * 17 * 29) + (self.sickles * 29) + self.knuts
        total_knuts_2 = (transfer_amount.galleons * 17 * 29) + (transfer_amount.sickles * 29) + transfer_amount.knuts
        return total_knuts_1 < total_knuts_2

    def conversion(self):
        if self.knuts >= 29:
            converted_sickles = self.knuts / 29
            self.knuts %= 29
            self.sickles += int(converted_sickles)
        if self.sickles >= 17:
            converted_galleons = self.sickles / 17
            self.sickles %= 17
            self.galleons += int(converted_galleons)
        return Vault(self.galleons, self.sickles, self.knuts)


def main():
    print(
    "Welcome to the Hogwarts Student Bank Managament System!\n"
    "To start, type a number corresponding to the options below:\n"
    "1 - View Student\n"
    "2 - Search Students\n"
    "3 - Add Students\n"
    "4 - Remove Students\n"
    "5 - Deposit Money\n"
    "6 - Transfer Money"
)
    while True:
        try:
            select = int(input().strip())
            if select in (1,2,3,4,5,6):
                break
            else:
                print("Please enter one of the numbers.")
        except ValueError:
            print("Please enter a number.")
    match select:
        case 1:
            view()
        case 2:
            search()
        case 3:
            add_student()
        case 4:
            remove_student()
        case 5:
            deposit_money()
        case 6:
            transfer_money()

def view():
    name_length = []
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        student_view_list = list(reader)
        for row in student_view_list:
            name_length.append(len(row["name"]))
        fieldnames = reader.fieldnames
        print(f"{fieldnames[0].capitalize():<{max(name_length) + 1}}{fieldnames[1].capitalize()}")
        for row in sorted(student_view_list, key=lambda row: row["name"]):
            print(f"{row["name"]:<{max(name_length) + 1}}{row["house"]}")

def search():
    print("Search by:\n"
          "1 - Student\n"
          "2 - House")
    while True:
        try:
            select = int(input().strip())
            if select in (1,2):
                break
            else:
                print("Please enter from one of the numbers.")
        except ValueError:
            print("Please enter a number.")
    match select:
            case 1:    
                name = input("Name of student: ").lower().strip()
            case 2:
                name = input("Name of house: ").lower().strip()
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        search_list = list(reader)
        name_found = False
        if select == 1:    
            choice = "name"
        else:
            choice = "house"
        for row in sorted(search_list, key=lambda row: row["name"]):
            if name in row[choice]:
                name_found = True
                print(f"Name: {row["name"].title()}\nHouse: {row["house"].title()}")
        if name_found == False:
            print(f"The {choice} is not found.")

def add_student():
    student_name = (input("Student Name: ")).lower().strip()
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        search_list = list(reader)
        student_names = []
        for row in search_list:
                student_names.append(row["name"])
        if student_name not in student_names:
            student_house = (input("Student House: ")).lower().strip()
            houses = ["gryffindor", "hufflepuff", "ravenclaw", "slytherin"]
            house_found = False
            for row in houses:
                if student_house == row:
                    house_found = True
                    with open("Students.csv", "a", newline="") as file:
                        w = csv.writer(file)
                        w.writerow([student_name, student_house,0, 0, 0])
            if house_found == False:
                print("The house not found.")
        else:
            print("The student already exists.")

def remove_student():
    name_length = []
    students = []
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        student_view_list = list(reader)
        for row in student_view_list:
            name_length.append(len(row["name"]))
        fieldnames = reader.fieldnames
        print(f"{'':2}{fieldnames[0].capitalize():<{max(name_length) + 1}}{fieldnames[1].capitalize()}")
        for row in enumerate(sorted(student_view_list, key=lambda row: row["name"]), start=1):
            print(f"{row[0]} {row[1]["name"]:<{max(name_length) + 1}}{row[1]["house"]}")
        for i in sorted(student_view_list, key=lambda row: row["name"]):
            students.append(i)
        while True:
            try:
                remove_select = int(input("Enter number to remove: "))
                if remove_select <= 0 or remove_select > len(students):
                    print("The number is outside of the range.")
                else: 
                    break
            except ValueError:
                print("Please enter a valid number.")
        students.remove(students[remove_select - 1])
        with open("Students.csv", "w",  newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for row in students:
                writer.writerow(row)

def deposit_money():
    print("Enter Student: ")
    student_search = input("Name of student: ").lower().strip()
    with open("Students.csv", "r") as file: 
        reader = csv.DictReader(file)
        search_list = list(reader)
        student_found = False
        for row in search_list:
            if student_search == row["name"]:
                student_found = True
                int_amount = Vault(row["galleons"], row["sickles"], row["knuts"])
                print(f"Student's Balance:\nGalleons: {row["galleons"]}\nSickles: {row["sickles"]}\nKnuts: {row["knuts"]}")
                print("Enter your currency accordingly:")
                currencies = ["galleons", "sickles", "knuts"]
                currencies_amount = {}
                for currency_type in currencies:
                    while True:
                        try:
                            amount = int(input(f"{currency_type}: ").strip())
                            if amount < 0:
                                print("Enter a positive amount.")
                                continue
                            currencies_amount[currency_type] = amount
                            break
                        except ValueError:
                            print("Input a valid number.")
                add_amount = Vault(currencies_amount["galleons"], currencies_amount["sickles"], currencies_amount["knuts"])
                total_amount = int_amount + add_amount
                total_amount.conversion()
                row["galleons"] = total_amount.galleons
                row["sickles"] = total_amount.sickles
                row["knuts"] = total_amount.knuts
                with open("Students.csv", "w",  newline="") as file:
                    fieldnames = ["name","house","galleons","sickles","knuts"]
                    writer = csv.DictWriter(file, fieldnames = fieldnames)
                    writer.writeheader()
                    writer.writerows(search_list)
                print(f"Updated amount:\nGalleons: {row["galleons"]}\nSickles: {row["sickles"]}\nKnuts: {row["knuts"]}")
                break
        if student_found == False:
            print("The student is not found.")

def transfer_money():
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        search_list = list(reader)
    giver_row = None
    receiver_row = None
    giver = input("Enter student to give: ").lower().strip()
    giver_found = False
    for row in search_list:
        if giver == row["name"]:
            giver_found = True
            giver_row = row
            receiver = input("Enter student to receive: ").lower().strip()
            if receiver == giver:
                print("Error! Giver cannot be the receiver.")
                break
            receiver_found = False
            for row in search_list:
                if receiver == row["name"]:
                    receiver_found = True
                    receiver_row = row
                    int_amount = Vault(giver_row["galleons"], giver_row["sickles"], giver_row["knuts"])
                    print(f"Student's Balance:\nGalleons: {giver_row["galleons"]}\nSickles: {giver_row["sickles"]}\nKnuts: {giver_row["knuts"]}\n"
                            "Enter your amount to transfer:")
                    currencies = ["galleons", "sickles", "knuts"]
                    currencies_amount = {}
                    for currency_type in currencies:
                        while True:
                            try:
                                amount = int(input(f"{currency_type}: ").strip())
                                if amount < 0:
                                    print("Enter a positive amount.")
                                    continue
                                currencies_amount[currency_type] = amount
                                break
                            except ValueError:
                                print("Input a valid number.")
                    transfer_amount = Vault(currencies_amount["galleons"], currencies_amount["sickles"], currencies_amount["knuts"])
                    if int_amount < transfer_amount:
                        print("Error! The transfer amount is larger than the student's deposit.")
                        break
                    deduct_amount = int_amount - transfer_amount
                    giver_row["galleons"] = deduct_amount.galleons
                    giver_row["sickles"] = deduct_amount.sickles
                    giver_row["knuts"] = deduct_amount.knuts
                    print(f"Updated amount:\n{giver_row["name"].capitalize()}\nGalleons: {giver_row["galleons"]}\nSickles: {giver_row["sickles"]}\nKnuts: {giver_row["knuts"]}")
                    receiver_found = True
                    receiver_balance = Vault(receiver_row["galleons"], receiver_row["sickles"], receiver_row["knuts"])
                    receiver_amount = transfer_amount + receiver_balance
                    receiver_row["galleons"] = receiver_amount.galleons
                    receiver_row["sickles"] = receiver_amount.sickles
                    receiver_row["knuts"] = receiver_amount.knuts
                    print(f"{receiver_row["name"].capitalize()}\nGalleons: {receiver_row["galleons"]}\nSickles: {receiver_row["sickles"]}\nKnuts: {receiver_row["knuts"]}")
                    with open("Students.csv", "w",  newline="") as file:
                        fieldnames = ["name","house","galleons","sickles","knuts"]
                        writer = csv.DictWriter(file, fieldnames = fieldnames)
                        writer.writeheader()
                        writer.writerows(search_list)
                    break
            if receiver_found == False:
                print("The receiver is not found.")
    if giver_found == False:
        print("The giver is not found.")

if __name__ == "__main__":
    main()