# API de Integracao Aladdin

API REST em Django para consultar os precos de tapetes da API externa da loja e retornar os dados junto com a data informada.

## Tecnologias

- Python 3.10+
- Django
- Django REST Framework
- drf-spectacular para Swagger/OpenAPI
- httpx para consumo da API externa

## Como rodar

1. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows:

```bash
.venv\Scripts\activate
```

No Linux/macOS:

```bash
source .venv/bin/activate
```

2. Instale as dependencias:

```bash
pip install -r requirements.txt
```

3. Rode as migracoes:

```bash
python manage.py migrate
```

4. Inicie o servidor:

```bash
python manage.py runserver
```

5. Acesse a documentacao interativa:

```text
http://127.0.0.1:8000/api/docs/
```

## Endpoint

### GET `/api/precos/`

Consulta a API externa `https://testedefensoriapr.pythonanywhere.com/precos` e retorna os dados encontrados junto com a data informada.

Parametro de query string:

| Nome | Tipo | Obrigatorio | Exemplo |
| --- | --- | --- | --- |
| `data` | data no formato `AAAA-MM-DD` | Sim | `2026-05-27` |

Exemplo de chamada:

```bash
curl "http://127.0.0.1:8000/api/precos/?data=2026-05-27"
```

Exemplo de resposta:

```json
{
  "data": "2026-05-27",
  "precos": [
    {
      "id": 1,
      "nome": "Retangulo",
      "tipo": 4,
      "valor_m2": 2.46
    }
  ]
}
```

Se a API externa estiver indisponivel, a API retorna status `503` com uma mensagem amigavel:

```json
{
  "erro": "Nao foi possivel consultar os precos no momento. Tente novamente mais tarde."
}
```

## Testes

Execute:

```bash
python manage.py test
```
