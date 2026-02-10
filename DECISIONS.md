# DECISIONS (keuzes en redenen)

## Project
- Naam: DevOpsHer
- Concept: Order API + Worker
- Reden: kleinste project dat toch voldoet aan alle eisen (GET/POST, queue, 2 db’s, docker-compose, tests)

## Tech keuzes
- API: (nog invullen) bijv. FastAPI
- Worker: Python script (consumer)
- Queue: RabbitMQ
- Databases: 2x Postgres (orders-db en worker-db)

## 12-factor afspraken
- Config via env vars (.env.example)
- Backing services via compose
- Logs naar stdout/stderr
- Stateless containers (state in db/queue)