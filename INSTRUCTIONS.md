# INSTRUCTIONS (eerst lezen)

Dit project is bedoeld voor een DevOps/12-factor assessment. Werk klein en duidelijk.
Lees dit bestand voordat je code toevoegt of wijzigt.

## Doel (school-eisen)
- Minstens 1 externe service (benaderbaar van buitenaf) met:
  - GET endpoint
  - POST endpoint
  - minstens 1 unittest
- Minstens 1 extra service die gebruikt wordt door de externe service
  - eigen database
  - minstens 1 unittest
- Services communiceren via een message queue
- Alles draait via Docker + docker-compose

## Afspraken
- Elke service heeft een eigen map, eigen Dockerfile, eigen requirements.
- Config komt via environment variables (geen secrets in git).
- Logs naar stdout/stderr (print/logging).
- Houd de scope klein: “orders” is genoeg.

## Werkwijze bij wijzigingen
1. Check TODO.md en werk één item tegelijk af.
2. Maak kleine commits met duidelijke messages.
3. Voeg of update tests als je gedrag wijzigt.
4. Update README.md als er iets verandert in run-instructies.

## Test-regel
- Elke service moet minimaal 1 unittest hebben.
- Tests moeten lokaal en in Docker uitvoerbaar zijn.

## Definition of Done (per taak)
- Code werkt (start zonder errors)
- Minimale test(s) erbij
- Documentatie bijgewerkt (waar nodig)

## Prompt voor codex/AI (optioneel)
Als je een AI gebruikt, geef dit mee:
- Lees eerst INSTRUCTIONS.md en TODO.md.
- Werk alleen aan het eerstvolgende TODO-item.
- Voeg minimaal 1 test toe of pas tests aan.
- Laat projectstructuur intact en houd het klein.