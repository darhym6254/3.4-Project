import datetime

menu_options = ["Input Data", "View Current Data", "Generate Report"]


def convertData(data):
    return data * 2.54


def getInput():
    num_entries = int(input("How many entries are you inputting? "))

    for i in range(num_entries):
        date = input("Enter a date: ")
        rain_in = float(input("Enter the rain amount in inches for the inputted date: "))

        # Call convertData, passing rain in inches, returns rain amount in cm
        rain_cm = convertData(rain_in)

        print("The following was saved at", str(datetime.datetime.now()), ":")
        print(str(date) + "," + str(rain_in) + "," + str(rain_cm))


print("darhym6254's Spreadsheet Automation Menu")
print("Choose a number from the following options")

for i, option in enumerate(menu_options):
    print(i + 1, option)

choice = input()

if choice == "1" or choice == "2" or choice == "3":
    print("You selected", choice, "at", datetime.datetime.now())
else:
    print("Error: invalid choice selected")

if choice == "1":
    getInput()
else:
    print("Error: The chosen functionality is not implemented yet")
