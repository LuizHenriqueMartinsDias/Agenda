from manipulate_agendas import create_agenda, list_agendas


def menu():
    while True:
        try:
            print("----------MENU---------")
            print(" 1 - Select agenda")
            print(" 2 - Create agenda")
            print(" 3 - List agendas")
            print(" 4 - Delete agenda")
            print(" 5 - Leave")
            opcao = int(input("Digit an option: "))
            match opcao:
                case 1:
                    show_agendas()
                    selected = int(input("Digit an option: "))

                case 2:
                    agenda = create_agenda(input("Enter agenda name: "))
                    if agenda:
                        return agenda
                    else:
                        print("Invalid agenda name")
                case 3:
                    show_agendas()
                case 4:
                    break
                case 5:
                    return None
                case _:
                    continue
        except ValueError:
            continue

def show_agendas():
    for i, agenda in enumerate(list_agendas()):
        print(f"{i}. {agenda}")
def wait():
    input("Press ENTER to continue")