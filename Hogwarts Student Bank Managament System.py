import csv

def main():
    print(
    "Welcome to the Hogwarts Student Bank Managament System\n"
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
            select = int(input())
            if select in (1,2,3,4,5,6):
                break
            else:
                print("Please enter from one of the numbers.")
        except ValueError:
            print("Please enter from one of the numbers.")
    match select:
        case 1:
            view_student()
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

def view_student():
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
                select = int(input())
                if select in (1,2):
                    break
                else:
                    print("Please enter from one of the numbers.")
            except ValueError:
                print("Please enter from one of the numbers.")
    match select:
            case 1:    
                category = input("Name of student: ").lower()
            case 2:
                category = input("Name of house: ").lower()
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        search_list = list(reader)
        found = False
        if select == 1:    
            choice = "name"
        else:
            choice = "house"
        for row in sorted(search_list, key=lambda row: row["name"]):
            if category in row[choice]:
                print(f"Name: {row["name"].title()}\nHouse: {row["house"].title()}")
                found = True
        if found == False:
            print("Not found.")

def add_student():
    student_name = (input("Student Name: "))
    houses = ["gryffindor", "hufflepuff", "ravenclaw", "slytherin"]
    house = False
    student_house = (input("Student House: ")).lower()
    for row in houses:
        if student_house == row:
            with open("Students.csv", "a", newline="") as file:
                w = csv.writer(file)
                w.writerow([student_name, student_house])
            house = True
    if house == False:
        print("House not found.")

def remove_student():
    students = []
    name_length = []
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
            remove_select = int(input("Enter number to remove: "))
            if remove_select <= 0:
                print("Number outside of range.")
            else: 
                break
        students.remove(students[remove_select - 1])
        with open("Students.csv", "w",  newline="") as file:
            writer = csv.DictWriter(file, fieldnames)
            writer.writeheader()
            for row in students:
                writer.writerow(row)

class Vault():
    def __init__(self, galleons, sickles, knuts):
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts

    def __add__(self, add_amount):
        total_galleons = int(self.galleons) + int(add_amount.galleons)
        total_sickles = int(self.sickles) + int(add_amount.sickles)
        total_knuts = int(self.knuts) + int(add_amount.knuts)
        if total_knuts >= 29:
            converted_sickles = total_knuts / 29
            total_knuts %= 29
            total_sickles += int(converted_sickles)
            if total_sickles >= 17:
                converted_galleons = total_sickles / 17
                total_sickles %= 17
                total_galleons += int(converted_galleons)
        return Vault(total_galleons, total_sickles, total_knuts)
    
    def __sub__(self, transfer_amount):
        total_galleons = int(self.galleons) - int(transfer_amount.galleons)
        total_sickles = int(self.sickles) - int(transfer_amount.sickles)
        total_knuts = int(self.knuts) - int(transfer_amount.knuts)
        if total_knuts >= 29:
            converted_sickles = total_knuts / 29
            total_knuts %= 29
            total_sickles += int(converted_sickles)
            if total_sickles >= 17:
                converted_galleons = total_sickles / 17
                total_sickles %= 17
                total_galleons += int(converted_galleons)
        return Vault(total_galleons, total_sickles, total_knuts)
    
    def __lt__(self, transfer_amount):
        total_knuts1 = (self.galleons * 17 * 29) + (self.sickles * 29) + self.knuts
        total_knuts2 = (transfer_amount.galleons * 17 * 29) + (transfer_amount.sickles * 29) + transfer_amount.knuts
        return total_knuts1 < total_knuts2
    
student_amount = []

def deposit_money():
    print("Enter Student: ")
    student_search = input("Name of student: ")
    with open("Students.csv", "r") as file: 
        reader = csv.DictReader(file)
        student_search_list = list(reader)
        for row in student_search_list:
            if student_search in row["name"]:
                int_amount = Vault(row["galleons"], row["sickles"], row["knuts"])
                print(f"Student's Balance:\nGalleons: {row["galleons"]}\nSickles: {row["sickles"]}\nKnuts: {row["knuts"]}")
                print("Enter your currency as listed:")
                galleons = input("Galleons: ")
                sickles = input("Sickles: ")
                knuts = input("Knuts: ")
                add_amount = Vault(galleons, sickles, knuts)
                total_amount = int_amount + add_amount
                row["galleons"] = total_amount.galleons
                row["sickles"] = total_amount.sickles
                row["knuts"] = total_amount.knuts
                with open("Students.csv", "w",  newline="") as file:
                    fieldnames = ["name","house","galleons","sickles","knuts"]
                    writer = csv.DictWriter(file, fieldnames = fieldnames)
                    writer.writeheader()
                    writer.writerows(student_search_list)
                print(f"Updated amount:\nGalleons: {row["galleons"]}\nSickles: {row["sickles"]}\nKnuts: {row["knuts"]}")
                break
            else:
                print("Student not found")
                break

def transfer_money():
    giver = input("Enter student to give: ")
    with open("Students.csv", "r") as file:
        reader = csv.DictReader(file)
        student_search_list = list(reader)
        for row in student_search_list:
            if giver in row["name"]:
                int_amount = Vault(row["galleons"], row["sickles"], row["knuts"])
                print(f"Student's Balance:\nGalleons: {row["galleons"]}\nSickles: {row["sickles"]}\nKnuts: {row["knuts"]}")
                print("Enter your amount to transfer:")
                galleons = input("Galleons: ")
                sickles = input("Sickles: ")
                knuts = input("Knuts: ")
                transfer_amount = Vault(galleons, sickles, knuts)
                if int_amount < transfer_amount:
                    print("Error! The transfer amount is larger than the student's deposit.")
                    break
                else:
                    receiver = input("Enter student to receive: ")
                    for row in student_search_list:
                        receiver_balance = Vault(row["galleons"], row["sickles"], row["knuts"])
                        if receiver in row["name"]:
                            receiver_amount = transfer_amount + receiver_balance
                            row["galleons"] = receiver_amount.galleons
                            row["sickles"] = receiver_amount.sickles
                            row["knuts"] = receiver_amount.knuts
                        if giver in row["name"]:
                            deduct_amount = int_amount - transfer_amount
                            row["galleons"] = deduct_amount.galleons
                            row["sickles"] = deduct_amount.sickles
                            row["knuts"] = deduct_amount.knuts
                        with open("Students.csv", "w",  newline="") as file:
                            fieldnames = ["name","house","galleons","sickles","knuts"]
                            writer = csv.DictWriter(file, fieldnames = fieldnames)
                            writer.writeheader()
                            writer.writerows(student_search_list)
                            print(f"Updated amount:\nGalleons: {row["galleons"]}\nSickles: {row["sickles"]}\nKnuts: {row["knuts"]}")        
            else:
                break
        
if __name__ == "__main__":
    remove_student()