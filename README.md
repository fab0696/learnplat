# LearnPlat - Plataforma de Capacitación y Desarrollo

Aplicación diseñada para acompañar programas de formación y multiplicar el conocimiento dentro de una empresa. Permite gestionar participantes, líderes y facilitadores (Users), módulos de aprendizaje y recursos (Posts), y dudas o debates (Comments).

## Instalación

1. Clonar el repositorio:
   ```bash
   git clone <repo-url>
   cd learnplat
   ```

2. Instalar dependencias con UV:
   ```bash
   uv sync
   ```

3. Copiar el archivo de variables de entorno:
   ```bash
   cp .env.example .env
   ```

4. Ejecutar la aplicación:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

La API estará disponible en `http://localhost:8000`.

Documentación interactiva:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
