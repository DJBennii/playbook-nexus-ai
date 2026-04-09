# AI-Powered Ansible Automation Assistant

A FastAPI-based web application that takes natural language input to generate, validate, and simulate Ansible Playbooks using a local Ollama LLM (`llama3`). 

It features a sleek glassmorphic modern UI and a LangChain backend.

---

## Prerequisites
- **Docker** and **Docker Compose** installed on your machine.
- **Ollama** installed on your host machine with the `llama3` model pulled.
  ```bash
  ollama pull llama3
  ```

## Running with Docker Compose (Recommended)

To run the entire suite without installing Python dependencies on your host machine, you can use Docker. The application is configured to automatically communicate with your host's Ollama instance.

1. Ensure Ollama is running in the background on your host machine.
2. In the root of this project, build and start the container:
   ```bash
   docker-compose up --build -d
   ```
3. Open your browser and navigate to:
   ```http
   http://localhost:8000
   ```
4. To view the logs of the container:
   ```bash
   docker-compose logs -f
   ```
5. To stop the container:
   ```bash
   docker-compose down
   ```

## Local Development (Without Docker)

If you prefer to run it using your local Python installation:
```bash
pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
