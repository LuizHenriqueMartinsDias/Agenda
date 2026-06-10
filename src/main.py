from agenda import Agenda

agenda = Agenda("../data/agenda.csv")
agenda.add_contact("Luiz","31999875502","luizliviajujududa@gmail.com")
agenda.add_contact("walter","312312312312","walter@gmail.com")
print(agenda.df)
print(len(agenda.df))