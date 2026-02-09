# Gerenciador de tarefas IA

Aplicação Full Stack para gerenciamento de tarefas desenvolvida com **React** no frontend e **FastAPI (Python)** no backend.

## 🚀 Tecnologias

### Frontend
- React
- Axios

### Backend
- FastAPI
- Python
- Uvicorn

---

## 📌 Funcionalidades

- Criar tarefas
- Listar tarefas
- Status das tarefas
- Prioridade automática baseada em palavras-chave  
  (ex: tarefas com "urgente" recebem prioridade alta)

---

## ▶️ Como executar o projeto

### 1. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn
uvicorn main:app --reload

Backend disponível em:
http://127.0.0.1:8000/docs
```

### 2. Frontend

```bash
cd frontend
npm install
npm start

Frontend disponível em:
http://localhost:3000
```