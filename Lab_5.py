import pandas as pd

#1
df = pd.read_csv('demografia.csv', decimal='.', na_values='.', skipinitialspace=True)
df['KRAJE'] = df['KRAJE'].str.strip()
print(df)

#2
idx = df['2022'].idxmax()
print(df.loc[idx, 'KRAJE'], df.loc[idx, '2022'])

#3
dane = df.drop(columns='KRAJE')
rok = dane.max().idxmax()
wiersz = dane[rok].idxmax()
print(df.loc[wiersz, 'KRAJE'], rok, dane.loc[wiersz, rok])

#4
df = pd.DataFrame({"ID": [1, 2, 3, 4, 5], "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
"Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
"Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"], "Wiek": [35, 28, 40, 30, 45],
"Pensja": [8000, 4500, 6000, 5500, 7000],})


print(df[df["Pensja"] > 5000])


print(df.sort_values("Wiek"))


print(df.groupby("Stanowisko")["Pensja"].mean())


awanse = pd.DataFrame({"ID": [2, 4], "Nowe stanowisko": ["Starszy programista", "Manager"],})
wynik = pd.merge(df, awanse, on="ID", how="left")
print(wynik)

wynik.to_csv("pracownicy.csv", index=False, encoding="utf-8-sig")

wczytane = pd.read_csv("pracownicy.csv", encoding="utf-8-sig")
print(wczytane)
print("Czy wczytano poprawnie:", wynik.equals(wczytane))

#5
import pandas as pd

df = pd.DataFrame({"Nr_albumu": [1, 2, 3, 4, 5], "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
"Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],"Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
"Wiek": [22, 21, 24, 23, 25],})

print(df[df["Ocena"] > 4])

print(df.sort_values("Wiek"))

print(df.groupby("Ocena")["Wiek"].mean())

poprawa = pd.DataFrame({"Nr_albumu": [2, 5], "Ocena_poprawa": [4.0, 3.5],})
df = pd.merge(df, poprawa, on="Nr_albumu", how="left")
print(df)

df.to_csv("studenci.csv", index=False, encoding="utf-8-sig")

wczytane = pd.read_csv("studenci.csv", encoding="utf-8-sig")
print(wczytane)
print("Czy wczytano poprawnie:", df.equals(wczytane))

nowy = pd.DataFrame([{"Nr_albumu": 6, "Imię": "Ewa", "Nazwisko": "Lewandowska", "Ocena": 3.5, "Wiek": 22}])
df = pd.concat([df, nowy], ignore_index=True)
print(df)

print(df["Ocena"].unique())

print("Liczba studentów z oceną 5:", (df["Ocena"] == 5).sum())
