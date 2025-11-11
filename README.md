# TRABALHO ES2 – Microsserviços + DevOps

Dhara Hadi, Júlia Bettiol e Thomaz Szeckir

Microsserviços em Python/Flask:

- **currency-report**  
  - Endpoint de saúde: `GET /health`  
  - Endpoint de cotação atual (mock): `GET /quote?from=USD&to=BRL`

- **currency-history**  
  - Endpoint de saúde: `GET /health`  
  - Endpoint de histórico de cotações (mock): `GET /history?from=USD&to=BRL`

Ambos são executados via Docker Compose e podem ser integrados a um Naming Server / API Gateway, caso existam no ambiente principal do projeto.

## Como subir o ambiente

Na raiz do projeto:

```bash
docker compose up --build

Como testar via curl:

cd currency-report
curl http://localhost:8100/health
curl "http://localhost:8100/quote?from=USD&to=BRL"

cd currency-history
curl http://localhost:8101/health
curl "http://localhost:8101/history?from=USD&to=BRL"