# TODO (werkvolgorde)

## 0. Repository basis ✓
- [x] README.md invullen (wat is het project + hoe run je het)
- [x] .env.example invullen met alle variabelen
- [x] .gitignore aanvullen (Python, venv, __pycache__, .env)

## 1. Docker compose basis ✓
- [x] docker-compose.yml: rabbitmq + orders-db + worker-db + order-api + order-worker
- [x] Volumes voor databases (data persistent)
- [x] Healthchecks (optioneel maar netjes)

## 2. Order API (extern)
- [ ] GET /health
- [ ] POST /orders (opslaan in orders-db)
- [ ] GET /orders (ophalen uit orders-db)
- [ ] Na POST: publish event naar RabbitMQ (bijv. order.created)
- [ ] Unit test voor minimaal 1 endpoint

## 3. Worker service (intern)
- [ ] Consumer die luistert op RabbitMQ queue
- [ ] Verwerking: schrijf order_id weg in worker-db (processed_orders)
- [ ] Unit test voor de message handler/logica

## 4. Documentatie voor assessment
- [ ] docs/architecture.md: korte uitleg (services, db’s, queue)
- [ ] docs/endpoints.md: endpoints + voorbeeld requests
- [ ] README.md: stappen om alles te starten + tests draaien

## 5. Extra (als tijd over is)
- [ ] Linting (ruff/flake8) en formatting
- [ ] GitHub Actions CI: run tests