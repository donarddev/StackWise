# StackWise AI

StackWise AI is a Flet-based decision support platform that helps teams choose the right software stack for a project.
It combines deterministic recommendation logic with local LLM explanations through Ollama.

## Features

- Language recommendation based on project profile, team size, experience, and deadlines
- Framework suggestion aligned with language and delivery constraints
- SDLC recommendation (for example Agile, Waterfall, Spiral)
- AI chatbot powered by Ollama for rationale and architecture guidance
- Documentation explorer for static knowledge datasets

## Tech Stack

- Python
- Flet
- Ollama (local inference)

## Architecture

The project follows a clean layered architecture:

- Views/UI: Flet components and app shell
- Controllers: workflow coordination and response shaping
- Services: business rules and orchestration
- Repository: static JSON data access and validation
- DTO/Models: typed request/response contracts
- Config: centralized settings and runtime configuration

## Installation

1. Clone the repository:

```bash
git clone <your-repository-url>
cd StackWise-AI
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Ensure Ollama is running locally:

```bash
ollama serve
```

5. Run the application:

```bash
python main.py
```

## Configuration

Runtime settings are defined in `stackwise_ai/config/settings.py`.

Environment variables:

- `OLLAMA_URL` (default: `http://localhost:11434/api/generate`)
- `OLLAMA_MODEL` (default: `llama3.2`)
- `OLLAMA_TIMEOUT_SECONDS` (default: `30`)

## Usage

1. Open the Recommendations view and fill out the project profile.
2. Generate a recommendation for language, framework, and SDLC model.
3. Use the Chatbot view to ask for tradeoffs or architecture explanations.
4. Browse the Documentation view to inspect supported stack metadata.

## Screenshots

Add screenshots here after publishing:

- Dashboard screenshot
- Recommendation form screenshot
- Chatbot screenshot
- Documentation explorer screenshot

## Future Improvements

- Add persistence for recommendation history
- Add exportable recommendation reports (PDF/Markdown)
- Add unit tests and integration tests for service layer
- Add CI pipeline for linting and checks
- Add containerized deployment profile

## License

Choose a license before publication (for example MIT).
