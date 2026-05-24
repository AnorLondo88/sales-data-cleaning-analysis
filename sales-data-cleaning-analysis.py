import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------------------------------------------------------
# CREAZIONE DATASET
# -----------------------------------------------------------------------------------

df = pd.DataFrame({
    "Data": [
        "2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
        "2025-01-03", "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05",
        None, "2025-01-06"
    ],
    "Prodotto": [
        "A", "B", "A", "B", "A",
        "B", "C", "A", "C", "B",
        "A", None
    ],
    "Vendite": [
        10, 5, 12, None, 9,
        8, 4, 11, "7", -2,
        None, 6
    ],
    "Prezzo": [
        2.5, 3.0, 2.5, 3.0, None,
        3.1, 5.0, 2.6, 5.0, 3.0,
        2.5, 4.0
    ]
})

# -----------------------------------------------------------------------------------
# ANALISI INIZIALE DATASET
# -----------------------------------------------------------------------------------

print("Prime righe dataset:")
print(df.head(), "\n")

print("Informazioni dataset:")
print(df.info(), "\n")

print("Statistiche dataset:")
print(df.describe(include="all"), "\n")

# -----------------------------------------------------------------------------------
# PULIZIA DATI
# -----------------------------------------------------------------------------------

# conversione tipi dati
df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
df["Vendite"] = pd.to_numeric(df["Vendite"], errors="coerce")
df["Prezzo"] = pd.to_numeric(df["Prezzo"], errors="coerce")

# rimozione record inutilizzabili
df = df.dropna(subset=["Data", "Prodotto"])

# gestione valori mancanti
df["Vendite"] = df["Vendite"].fillna(0)
df["Prezzo"] = df["Prezzo"].fillna(df["Prezzo"].mean())

# rimozione valori negativi
df.loc[df["Vendite"] < 0, "Vendite"] = 0

# rimozione duplicati
df = df.drop_duplicates()

print("Dataset dopo pulizia:")
print(df.info(), "\n")

# -----------------------------------------------------------------------------------
# CREAZIONE COLONNA RICAVO
# -----------------------------------------------------------------------------------

df["Ricavo"] = df["Vendite"] * df["Prezzo"]

# -----------------------------------------------------------------------------------
# ANALISI DATI
# -----------------------------------------------------------------------------------

# vendite totali per prodotto
vendite_totali = (
    df.groupby("Prodotto")["Vendite"]
    .sum()
    .sort_values(ascending=False)
)

print("Vendite totali per prodotto:")
print(vendite_totali, "\n")

# ricavi per prodotto
ricavi_per_prodotto = (
    df.groupby("Prodotto")["Ricavo"]
    .sum()
    .sort_values(ascending=False)
)

print("Ricavi per prodotto:")
print(ricavi_per_prodotto, "\n")

# prodotto più e meno venduto
prodotto_piu_venduto = vendite_totali.idxmax()
prodotto_meno_venduto = vendite_totali.idxmin()

print("Prodotto più venduto:", prodotto_piu_venduto)
print("Prodotto meno venduto:", prodotto_meno_venduto, "\n")

# vendite giornaliere
vendite_giornaliere = df.groupby("Data")["Vendite"].sum()

print("Vendite giornaliere:")
print(vendite_giornaliere, "\n")

# media vendite giornaliere
vendite_medie_giornaliere = vendite_giornaliere.mean()

print("Media vendite giornaliere:")
print(round(vendite_medie_giornaliere, 2), "\n")

# -----------------------------------------------------------------------------------
# VISUALIZZAZIONI
# -----------------------------------------------------------------------------------

# grafico vendite per prodotto
plt.figure(figsize=(8, 5))
plt.bar(vendite_totali.index, vendite_totali.values)

plt.title("Vendite Totali per Prodotto")
plt.xlabel("Prodotto")
plt.ylabel("Vendite")

plt.show()

# grafico ricavi per prodotto
plt.figure(figsize=(8, 5))
plt.bar(ricavi_per_prodotto.index, ricavi_per_prodotto.values)

plt.title("Ricavi Totali per Prodotto")
plt.xlabel("Prodotto")
plt.ylabel("Ricavi (€)")

plt.show()

# andamento vendite giornaliere
plt.figure(figsize=(8, 5))

plt.plot(
    vendite_giornaliere.index,
    vendite_giornaliere.values,
    marker="o"
)

plt.title("Andamento Vendite Giornaliere")
plt.xlabel("Data")
plt.ylabel("Vendite")

plt.xticks(rotation=45)

plt.show()

# -----------------------------------------------------------------------------------
# ESPORTAZIONE CSV
# -----------------------------------------------------------------------------------

df.to_csv("vendite_pulite.csv", index=False)

print("File vendite_pulite.csv salvato correttamente.")