# Materiais e codigos do curso Jornada Python (Hashtag Treinamentos)

Organizado por aula: apostilas em PDF, dados (CSV), notebooks e scripts.

## Aulas

| Aula | Tema | Principais arquivos |
|---|---|---|
| 1 | Automacao de tarefas e bots | `gabarito.py` (automacao com pyautogui), `pegar_posicao.py`, `produtos.csv` |
| 2 | Analise de dados com Python | `inicial.ipynb` (praticar), `gabarito.ipynb` (resolvido), `cancelamentos.csv` |
| 3 | Previsao com Machine Learning | `inicial.ipynb`, `gabarito.ipynb`, `clientes.csv`, `novos_clientes.csv` |
| 4 | Chatbot com IA em tempo real | `main.py` (Streamlit + OpenAI), `Alternativo/` (Flask + Socket.IO) |

Cada aula tem a apostila em PDF na propria pasta.

## Requisitos

```bash
pip install -r requirements.txt
```

- Aula 1: `pyautogui` (no Linux pode precisar de `python3-tk`/X11; roda melhor com tela real).
- Aula 2: `pandas`, `plotly` (notebooks: abra com Jupyter/VS Code).
- Aula 3: `pandas`, `scikit-learn`.
- Aula 4: `streamlit`, `openai` (versao Streamlit) ou `flask`, `flask-socketio` (versao alternativa).

## Chatbot da Aula 4 (chave da OpenAI)

A chave **nao** fica no codigo. Defina no ambiente:

```bash
export OPENAI_API_KEY="sua-chave"
streamlit run "Aula 4 - Criacao de Chatbot com IA em Tempo Real/main.py"
```

Ha um `.env.example` como referencia. Nunca commite o `.env` (ja esta no `.gitignore`).

## Aviso de seguranca

Uma chave da OpenAI estava escrita no `main.py` em commits antigos. Ela foi removida do arquivo atual,
mas **revogue-a** em https://platform.openai.com/api-keys e gere outra. O historico do git ainda contem a
chave antiga; se o repositorio for publico, vale limpar o historico (git filter-repo) ou, no minimo,
considerar a chave comprometida.

## Revisao de 20-12-2026

- Chave da OpenAI removida do codigo (agora `OPENAI_API_KEY` via ambiente) + `.env.example`.
- Chatbot (Streamlit): corrigido `if not "x" in dict` -> `if "x" not in dict`; erro amigavel quando falta a chave ou a API falha; modelo configuravel por `OPENAI_MODEL`.
- Chat Flask: corrigido `SECRET` -> `SECRET_KEY` (nome que o Flask usa de verdade), chave via ambiente, CORS restrito a mesma origem, mensagens vazias ignoradas.
- Removido `Alternativo/index.html`, identico a `templates/index.html` (quarentena).
- `.gitignore` para `__pycache__`, `.ipynb_checkpoints`, `.env` e venvs.
- `requirements.txt` com as dependencias reais (extraidas dos imports dos scripts/notebooks).
- Este README com o mapa das aulas.
