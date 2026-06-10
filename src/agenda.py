import pandas as pd

class Agenda:

    def __init__(self,path):
        self.df = pd.read_csv(path)

    def add_contact(self,name,number,email):
        if name not in self.df["name"].values:
            novo_contato = {
                "name": f"{name}",
                "number": f"{number}",
                "email": f"{email}"
            }
            self.df.loc[len(self.df)] = novo_contato
            self.df.to_csv("../data/agenda.csv", index=False)
        else:
            print(f"{name} already is a contact")
