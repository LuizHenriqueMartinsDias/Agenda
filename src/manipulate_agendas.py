import os

from validator_collection import directory_exists


def create_agenda(name:str) -> str|None:
    if directory_exists(f"../data/{name}.csv"):
        directory = f"../data/{name}.csv"
        open(directory, "w").close()
        return directory
    else:
        return None

def list_agendas() -> list[str]:
    agendas = []
    for file in os.listdir("../data/"):
        agendas.append(file)
    return agendas

def del_agenda(file_path):
    os.remove(file_path)
    return None