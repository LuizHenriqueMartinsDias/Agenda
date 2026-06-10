from agenda import Agenda
from manipulate_agendas import create_agenda, list_agendas, del_agenda


def menu():
    while True:
        try:
            print("----------MENU---------")
            print(" 1 - Select agenda")
            print(" 2 - Create agenda")
            print(" 3 - List agendas")
            print(" 4 - Delete agenda")
            print(" 5 - Leave")
            option = int(input("Digit an option: "))
            match option:
                case 1:
                    show_agendas()
                    index = int(input("Digit an option: "))
                    agendas = list_agendas()
                    selected_agenda = agendas[index]
                    return f"../data/{selected_agenda}"

                case 2:
                    agenda = create_agenda(input("Enter agenda name: "))
                    if agenda:
                        return agenda
                    else:
                        print("Invalid agenda name")
                case 3:
                    show_agendas()
                case 4:
                    show_agendas()
                    index = int(input("Digit an option: "))
                    agendas = list_agendas()
                    selected_agenda = agendas[index]
                    del_agenda(f"../data/{selected_agenda}"
                               )
                case 5:
                    return None
                case _:
                    continue
        except ValueError:
            continue

def show_agendas():
    for i, agenda in enumerate(list_agendas()):
        print(f"{i} - {agenda}")
    print()

def wait():
    input("Press ENTER to continue")


def menu_agenda(agenda:object) -> None:
    while True:
        try:
            print("----------MENU---------")
            print(" 1 - Search contact")
            print(" 2 - add contact")
            print(" 3 - List contacts")
            print(" 4 - Delete contact")
            print(" 5 - Leave")
            option = int(input("Digit an option: "))
            match option:
                case 2:
                    print("---------PREENCHA O NOVO CONTATO:")
                    name = input("Name.....: ")
                    number = input("Number..: ")
                    email = input("E-mail...: ")
                    if agenda.add_contact(name,number,email):
                        print(f"{name} has been added")
                    else:
                        print("error")
                case 3:

                    for contact in agenda.list_contacts():
                        print(f"Name.....: {contact[0]} \nNumber..: {contact[1]}\nE-mail...: {contact[2]} ")
                        print("-------------------------")
                case 5:
                    return None
        except ValueError:
            continue
