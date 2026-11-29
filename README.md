# Hälsostudie – Statistisk dataanalys och Pythonprogrammering

## Om projektet

Det här projektet är en individuell examination inom kursen Pythonprogrammering och statistisk dataanalys.

Syftet med projektet är att analysera ett hälsodataset med hjälp av statistiska metoder, visualiseringar, objektorienterad programmering och maskininlärning.

Jag undersöker bland annat samband mellan ålder, blodtryck, vikt, kolesterol, rökvanor och sjukdomsförekomst.

Projektet är uppdelat i två delar som finns på separata GitHub-brancher.

## Del 1 – Statistisk dataanalys

Branch: [del1](https://github.com/ktpzclau1/health-study/tree/del1)

I Del 1 har jag arbetat med:

- Beskrivande statistik
- Statistiska visualiseringar
- Simulering med NumPy
- Konfidensintervall med t-fördelning och bootstrap
- Hypotesprövning
- Statistisk styrka genom power-simulering
- Tolkning och jämförelse av statistiska resultat

## Del 2 – Pythonprogrammering och fördjupad analys

Branch: [del2](https://github.com/ktpzclau1/health-study/tree/del2)

I Del 2 har jag vidareutvecklat projektet genom att arbeta med:

- Funktioner och Python-moduler
- Objektorienterad programmering
- En egen HealthAnalyzer-klass
- Felhantering och automatiska tester
- Enkel linjär regression
- Multipel linjär regression
- Korrelationsanalys
- Fördjupade visualiseringar
- Modellutvärdering med MAE, RMSE och R²
- Jämförelse mellan regressionsmodeller och en baslinjemodell
- Residualanalys och standardisering av förklarande variabler

## Dataset

Datasetet innehåller 800 observationer och nio kolumner.

| Kolumn | Beskrivning |
|---|---|
| id | Deltagarens identifierare |
| age | Ålder |
| sex | Kön |
| height | Längd |
| weight | Vikt |
| systolic_bp | Systoliskt blodtryck |
| cholesterol | Kolesterol |
| smoker | Rökvanor |
| disease | Sjukdomsstatus, 0 eller 1 |

Datasetet finns i `data/health_study_dataset.csv`.

## Projektstruktur

```text
health-study/
├── data/
│   └── health_study_dataset.csv
├── src/
│   ├── __init__.py
│   ├── analysis_utils.py
│   └── health_analyzer.py
├── health_study_del1.ipynb
├── health_study_del2.ipynb
├── .gitignore
├── README.md
└── requirements.txt
```

## Teknik och bibliotek

Projektet är utvecklat med Python 3.14 i Visual Studio Code och Jupyter Notebook.

De huvudsakliga biblioteken är:

- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn

## Installation

Klona projektet och välj Del 2:

```powershell
git clone -b del2 https://github.com/ktpzclau1/health-study.git
cd health-study
```

Skapa en virtuell miljö med Python 3.14:

```powershell
py -3.14 -m venv .venv
```

Aktivera miljön i Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Installera biblioteken:

```powershell
python -m pip install -r requirements.txt
```

Öppna projektet i Visual Studio Code och välj Python-miljön från `.venv` som kernel.

Öppna `health_study_del2.ipynb` och kör alla celler från början.

För Del 1 används motsvarande notebook och requirements.txt på branchen `del1`.

## Reproducerbarhet

Jag använder relativa sökvägar för att läsa in datasetet.

Jag använder fasta slumptillstånd i simuleringar och vid uppdelning av träningsdata och testdata för att göra resultaten reproducerbara.

Bibliotekens versioner finns dokumenterade i requirements.txt.

## Slutsats och reflektion

Genom projektet har jag fått en bättre förståelse för hur Python kan användas för statistisk dataanalys och maskininlärning.

Jag har också lärt mig hur funktioner, klasser och moduler kan göra ett analysprojekt mer organiserat och återanvändbart.

Resultaten visar statistiska samband i datasetet, men de ska inte tolkas som bevis för medicinska orsakssamband.

Mer detaljerade resultat, metodmotiveringar och diskussioner finns i respektive notebook.

## Källor

- [Python Documentation](https://docs.python.org/3/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [Seaborn Documentation](https://seaborn.pydata.org/)
- [SciPy Documentation](https://docs.scipy.org/doc/scipy/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)

## Författare

Claudia Ramos

Individuell examination – Pythonprogrammering och statistisk dataanalys.