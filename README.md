# DevOpsHer – 12 Factor App Project

## Over dit project

Dit project is gemaakt voor het DevOps-vak en dient als basis voor het assessment. Het doel is om een zo klein mogelijk maar volledig werkend systeem te bouwen dat voldoet aan de eisen van de 12-factor app en de schoolopdracht.

Het project bestaat uit meerdere services die samenwerken via een message queue en elk hun eigen database hebben. Alles draait in Docker via docker-compose.

## Functioneel overzicht

### Services

**1. order-api (extern benaderbaar)**

* REST API die orders ontvangt en ophaalt
* Bevat:

  * `GET /orders`
  * `POST /orders`
  * `GET /health`
* Slaat data op in een eigen database (orders-db)
* Stuurt berichten naar de message queue na het aanmaken van een order
* Bevat unit tests

**2. order-worker (interne service)**

* Luistert naar berichten op de message queue
* Verwerkt nieuwe orders
* Slaat verwerkte data op in een eigen database (worker-db)
* Bevat unit tests

### Infrastructuur

* RabbitMQ → communicatie tussen services
* 2x Postgres → aparte database per service
* Docker + docker-compose → alles start samen op

## Projectstructuur

```
DevOpsHer/
│
├─ order-api/
│  ├─ app/
│  ├─ tests/
│  ├─ Dockerfile
│  └─ requirements.txt
│
├─ order-worker/
│  ├─ app/
│  ├─ tests/
│  ├─ Dockerfile
│  └─ requirements.txt
│
├─ docs/
│  ├─ architecture.md
│  └─ endpoints.md
│
├─ docker-compose.yml
├─ .env.example
├─ TODO.md
├─ INSTRUCTIONS.md
└─ README.md
```

## Hoe start je het project

### Vereisten

* Docker
* Docker Compose
* Git
* VS Code (aanbevolen)

### Stappen

1. Clone de repository:

```
git clone https://github.com/RedmarAlkema/DevOpsHer.git
cd DevOpsHer
```

2. Maak een lokale .env aan:

```
cp .env.example .env
```

3. Start alle services:

```
docker compose up --build
```

4. Stoppen:

```
docker compose down
```

## Tests uitvoeren

Per service kunnen tests uitgevoerd worden.

Voorbeeld (order-api):

```
cd order-api
pytest
```

Voorbeeld (worker):

```
cd order-worker
pytest
```

## 12-Factor principes in dit project

* Codebase: één Git repository
* Dependencies: vastgelegd in requirements.txt
* Config: via environment variables (.env)
* Backing services: databases en RabbitMQ via docker-compose
* Build/Release/Run: Docker images
* Processes: API en worker draaien als losse services
* Port binding: API exposeert een poort
* Logs: output naar de console
* Dev/prod parity: zelfde setup via containers

## School-eisen die worden afgedekt

* Extern benaderbare service met GET en POST
* Minstens 1 interne service
* Elke service heeft een eigen database
* Services communiceren via een message queue
* Docker en docker-compose configuratie
* Unit tests aanwezig

## Documentatie

Zie:

* `INSTRUCTIONS.md` → afspraken en werkwijze
* `TODO.md` → takenlijst
* `docs/architecture.md` → systeemoverzicht
* `docs/endpoints.md` → API beschrijving

## Status

Dit project wordt stap voor stap opgebouwd tijdens het vak.
De laatste versie in deze repository wordt gebruikt voor het assessment.