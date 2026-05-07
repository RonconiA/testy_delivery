from database import engine

try:

    connessione = engine.connect()

    print("finciona")

    connessione.close()

except Exception as errore:

    print("Error")

    print(errore)