from menu import *

def main():
    directory = menu()
    agenda = Agenda(directory)
    menu_agenda(agenda)

if __name__ == "__main__":
    main()