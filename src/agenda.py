from typing import Generator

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
            return True
        else:
            return False

    def list_contacts(self) -> Generator[list[str]]:
        i = 0
        while i<len(self.df):
            contact = self.df.iloc[i]
            yield [contact["name"],contact["number"],contact["email"]]
            i+=1