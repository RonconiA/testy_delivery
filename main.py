from fastapi import FastAPI
from routers import tipologie
from routers import ristoranti
from routers import piatti
from routers import ordini

app = FastAPI(
    title="API Pizzeria Ronconi"
)
# ROU
app.include_router(tipologie.router)
app.include_router(ristoranti.router)
app.include_router(piatti.router)
app.include_router(ordini.router)

# HOME
@app.get("/")
def home():

    return {
        "messaggio": "API Pizzeria Ronconi funciona"
    }
# questa è la funzione per aprire el data base