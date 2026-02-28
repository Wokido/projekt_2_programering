'''
Kompis lista.PY:  
Program: Vänlista (lägga till, ändra, ta bort)
 Detta program låter användaren hantera en lista med vänner. Man kan lägga till, ändra, ta bort,
visa alla vänner och avsluta programmet när som helst.

__author__  = "Lukas Garpö"
__version__ = "1.0.0"
__email__   = "nilslukasmalcon.garpo@elev.ga.dbgy.se"
'''
from Colors import bcolors
import os
os.system('cls')

# Lista som lagrar alla vänner
friends_list = []

# Visar huvudmenyn med olika val
def show_menu():

    print(bcolors.PURPLE + bcolors.BOLD + "\n--- MENY ---" + bcolors.DEFAULT)
    print(bcolors.GREEN  + "1. Lägg till vän")
    print(bcolors.BLUE   + "2. Ändra vän") 
    print(bcolors.YELLOW + "3. Ta bort vän")
    print(bcolors.CYAN   + "4. Visa alla vänner")
    print(bcolors.RED    + "/q = Avsluta programmet" + bcolors.DEFAULT)

#Lägger till en ny vän i listan.
def add_friend():
    name = input(bcolors.CYAN + "Skriv namnet på vännen (eller /q): " + bcolors.DEFAULT).strip()
    if name == "/q" or name == "":
        return "quit"

    if name in friends_list:
        print(bcolors.RED + "Den vännen finns redan i listan." + bcolors.DEFAULT)
    else:
        friends_list.append(name)
        print(bcolors.GREEN + f"{name} har lagts till!" + bcolors.DEFAULT)


#byter vännen i listan.
def change_friend():
    if not friends_list:
        print(bcolors.RED + "Listan är tom, inget att ändra." + bcolors.DEFAULT)
        return

    show_friends()
    choice = input(bcolors.BLUE + "Välj numret på vännen du vill ändra (eller /q): " + bcolors.DEFAULT)
    if choice == "/q":
        return "quit"

    if not choice.isdigit():
        print(bcolors.RED + "Du måste skriva en siffra." + bcolors.DEFAULT)
        return

    index = int(choice) - 1
    if index < 0 or index >= len(friends_list):
        print(bcolors.RED + "Ogiltigt nummer." + bcolors.DEFAULT)
        return

    new_name = input(bcolors.CYAN + "Skriv nytt namn: " + bcolors.DEFAULT).strip()
    if new_name == "":
        print(bcolors.RED + "Namnet kan inte vara tomt." + bcolors.DEFAULT)
        return

    friends_list[index] = new_name
    print(bcolors.GREEN + "Namnet har ändrats!" + bcolors.DEFAULT)

#Tar bort en vän i listan.
def remove_friend():
    if not friends_list:
        print(bcolors.RED + "Listan är tom, inget att ta bort." + bcolors.DEFAULT)
        return

    show_friends()
    choice = input(bcolors.YELLOW + "Välj numret på vännen du vill ta bort (eller /q): " + bcolors.DEFAULT)
    if choice == "/q":
        return "quit"

    if not choice.isdigit():
        print(bcolors.RED + "Du måste skriva en siffra." + bcolors.DEFAULT)
        return

    index = int(choice) - 1
    if index < 0 or index >= len(friends_list):
        print(bcolors.RED + "Ogiltigt nummer." + bcolors.DEFAULT)
        return

    removed = friends_list.pop(index)
    print(bcolors.YELLOW + f"{removed} har tagits bort." + bcolors.DEFAULT)

#Visar alla vänner i listan
def show_friends():
    print(bcolors.PURPLE + bcolors.BOLD + "\n--- VÄNNER ---" + bcolors.DEFAULT)
    if not friends_list:
        print(bcolors.RED + "Inga vänner i listan." + bcolors.DEFAULT)
    else:
        for i, friend in enumerate(friends_list, start=1):
            print(bcolors.CYAN + f"{i}. {friend}" + bcolors.DEFAULT)
    print(bcolors.BLUE + f"Antal vänner: {len(friends_list)}" + bcolors.DEFAULT)

#Huvudfunktionen som kör programmet
def main():
    print(bcolors.PURPLE + bcolors.BOLD + "Välkommen till vänlistan!" + bcolors.DEFAULT)

    while True:
        show_menu()
        choice = input(bcolors.DEFAULT + "Välj ett alternativ: ")

        if choice == "1":
            if add_friend() == "quit":
                break
        elif choice == "2":
            if change_friend() == "quit":
                break
        elif choice == "3":
            if remove_friend() == "quit":
                break
        elif choice == "4":
            show_friends()
        elif choice == "/q":
            break
        else:
            print(bcolors.RED + "Ogiltigt val, försök igen." + bcolors.DEFAULT)

    print(bcolors.PURPLE + "\nProgrammet avslutas." + bcolors.DEFAULT)
    print(bcolors.BLUE + f"Totalt antal vänner: {len(friends_list)}" + bcolors.DEFAULT)


main()