
Scelte Progettuali
Ho deciso di utilizzare FastAPI perché mi è sembrato più semplice e moderno per creare API REST.

FastAPI ha una struttura più leggera e facile da capire per un progetto piccolo come questo. Inoltre permette di creare endpoint rapidamente e la documentazione automatica facilita molto il testing delle API.

Ho scelto FastAPI anche perché volevo esercitarmi con route, modelli e validazioni utilizzando Python moderno.

L’organizzazione del codice è stata separata in moduli per mantenere una struttura più ordinata:

un modulo per ristoranti e menù
un modulo per gli ordini
un modulo per la connessione al database

In questo modo il progetto risulta più semplice da mantenere e comprendere.

Descrizione dello Sviluppo

Durante lo sviluppo ho implementato le principali funzionalità richieste dalla consegna.

Per prima cosa ho creato la struttura del database MySQL utilizzando SQLAlchemy come ORM. Successivamente ho sviluppato le API REST per gestire:

le tipologie
i ristoranti
il menù dei piatti
gli ordini

Ho implementato endpoint GET per consultare le informazioni ed endpoint POST per creare nuovi record, come nuovi piatti e nuovi ordini.

Ho inoltre realizzato due pagine HTML statiche:

una pagina per mostrare il catalogo dei ristoranti
una pagina per simulare l’invio di un ordine

Per il frontend ho utilizzato HTML, CSS e Bootstrap per creare un’interfaccia semplice e ordinata.

Le principali librerie utilizzate sono state:

FastAPI
SQLAlchemy
Uvicorn
Pydantic
MySQL Connector

Problematiche e Soluzioni

Durante lo sviluppo del progetto la principale difficoltà che ho incontrato è stata legata a piccoli errori di sintassi nel codice. Anche errori molto semplici, come nomi scritti male, parentesi mancanti o errori nei percorsi delle API, causavano problemi nel funzionamento dell’applicazione e degli endpoint.
In particolare, alcune API non rispondevano correttamente oppure generavano errori interni del server. Questo mi ha fatto capire quanto sia importante fare attenzione ai dettagli quando si lavora con FastAPI e con le connessioni al database.
Per risolvere questi problemi ho utilizzato soprattutto un metodo di prova ed errore, controllando con attenzione il codice e testando ogni endpoint singolarmente. Inoltre ho verificato passo per passo:

la corretta sintassi Python
gli import delle librerie
la struttura delle route
le relazioni tra le tabelle del database

Questa esperienza mi ha aiutato a comprendere meglio il debug del codice e il funzionamento generale delle API REST.

------------------------------------------------------------------------------------------------------------
| Tabella Principale | Tabella Relazionata | Tipo di Relazione | Chiave Esterna              | Spiegazione                               |
| ------------------ | ------------------- | ----------------- | --------------------------- | ----------------------------------------- |
| TIPOLOGIE          | RISTORANTI          | 1 a Molti         | `RISTORANTI.TIPOLOGIA_ID`   | Una tipologia può avere molti ristoranti. |
| RISTORANTI         | PIATTI              | 1 a Molti         | `PIATTI.RISTORANTE_ID`      | Un ristorante può avere molti piatti.     |
| CLIENTI            | ORDINI              | 1 a Molti         | `ORDINI.CLIENTE_ID`         | Un cliente può effettuare molti ordini.   |
| RISTORANTI         | ORDINI              | 1 a Molti         | `ORDINI.RISTORANTE_ID`      | Un ristorante può ricevere molti ordini.  |
| ORDINI             | DETTAGLI_ORDINE     | 1 a Molti         | `DETTAGLI_ORDINE.ORDINE_ID` | Un ordine può contenere molti prodotti.   |
| PIATTI             | DETTAGLI_ORDINE     | 1 a Molti         | `DETTAGLI_ORDINE.PIATTO_ID` | Un piatto può comparire in molti ordini.  |
TIPOLOGIE
    ↓
RISTORANTI
    ↓
PIATTI

CLIENTI
    ↓
ORDINI
    ↓
DETTAGLI_ORDINE
    ↑
PIATTI



 



