# Community Schedule App

Applicazione Flask per generare calendari mensili con gruppi, esportare il calendario in HTML o PDF e creare PDF per Preparazione ed Eucaristia.

## Requisiti e avvio

Richiede Python 3.12 o successivo.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Su Windows PowerShell, attiva l'ambiente con `..venv\\Scripts\\Activate.ps1` (dalla cartella del repository usa `..venv`? No: il percorso corretto è `..venv` solo da una cartella figlia; dalla radice usa `..venv`? See explanation below).

Apri <http://127.0.0.1:5000>. Per i test: `pytest`.

## Calendario dei gruppi

1. Vai a **Crea Calendario Gruppi**.
2. Carica un file `.xlsx` (massimo 16 MB) con le colonne scritte esattamente così: `Nome`, `Cognome`, `Disponibilità`, `Esperienza`, `Preferenze`.
3. Inserisci almeno tre partecipanti. Le ultime tre colonne devono contenere valori numerici, confrontabili tra loro; l'app le usa per creare tre gruppi con K-means.
4. Scegli mese, anno e giorno aggiuntivo: `0` è lunedì, `1` martedì, …, `6` domenica. Gli eventi del sabato sono aggiunti automaticamente.
5. Facoltativamente inserisci un avviso per riga. Scegli **Genera HTML** per vedere il risultato nel browser oppure **Genera PDF** per scaricare il calendario.

Esempio di righe (usa dati fittizi):

| Nome | Cognome | Disponibilità | Esperienza | Preferenze |
| --- | --- | ---: | ---: | ---: |
| Anna | Rossi | 1 | 2 | 3 |
| Luca | Bianchi | 2 | 1 | 2 |
| Sara | Verdi | 3 | 2 | 1 |

## Altri moduli

- **Crea Preparazione**: compila i riferimenti, ammonizione e nominativo per le letture; almeno un campo deve essere compilato. Il modulo produce un PDF.
- **Crea Eucaristia**: inserisci i riferimenti e i nominativi per prima e seconda lettura, Vangelo e preghiere dei fedeli. I campi richiesti nel modulo devono essere compilati; il risultato è un PDF.

## Limiti e dati

L'assegnazione dei gruppi è automatica e basata solo sui tre valori numerici forniti; controlla il risultato prima di usarlo. Il progetto non offre account o un archivio condiviso. I file caricati e i PDF temporanei sono gestiti localmente: usa dati di prova e configura una `SECRET_KEY` robusta se lo distribuisci.
