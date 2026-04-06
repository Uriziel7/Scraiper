# ScrAIper

**ScrAIper** is an AI-driven web scraping tool designed to simplify data extraction. By leveraging local LLMs and Pydantic schemas, it eliminates the need for manual CSS/XPath selector hunting. Simply define your data structure, and let the AI do the rest.

## Key Features
- **Zero-Selector Scraping:** Extract data by describing it in Python (Pydantic models) rather than writing complex selectors.
- **Local AI Processing:** Optimized for local execution using **Ollama**, ensuring data privacy and cost efficiency.
- **LLM-Friendly Content:** Uses the JinaAI API to convert messy HTML into clean, structured Markdown.
- **Schema-Driven Extraction:** Guarantees that the output matches your predefined JSON structure.

## Prerequisites
- [Ollama](https://ollama.ai/) installed and running.
- [uv](https://github.com/astral-sh/uv) (Python package manager) for easy dependency management.
- A GGUF model file (tested on`gemma-4-E2B-it-Q4_K_M.gguf`).

## Setup & Configuration

### 1. Add Your JinaAI API key in .env file
You can get one for free on the JinaAI website: https://jina.ai/reader/
   ```dotenv
   JINA_API_KEY=YOUR_API_KEY
   ```

### 2. Register Your Local Model
To use a custom GGUF model with Ollama, you need to create a `ModelFile`.

1. Create a file named `ModelFile` in the project directory:
   ```
   FROM "gemma-4-E2B-it-Q4_K_M.gguf"
   PARAMETER num_ctx 16384
   ```
2. Register the model in Ollama:
   ```bash
   ollama create gemma-4-E2B-it-Q4_K_M.gguf -f ModelFile
   ```

### 3. Define Your Data Schema
Modify `models.py` to define what data you want to extract:
```python
# Example
from pydantic import BaseModel
from typing import Optional

class JobOffer(BaseModel):
    title: str
    company: str
    requirements: list[str]
    salary_range: Optional[str] = None
```

### 4. Configure and Run
1. Import your Pydantic model into `main.py`.
2. Execute the scraper using `uv`:
   ```bash
   uv run main.py
   ```
## Working example:
```bash
Sending url: https://justjoin.it/job-offer/netguru-junior-mid-python-developer---freelance-warszawa-python
to the JinaAI API for Markdown conversion...

Markdown analysis by gemma-4-E2B-it-Q4_K_M.gguf:latest
Final JSON:
{
  "title": "Junior Python Developer - Freelance",
  "company": "Netguru",
  "requirements": [
    "English fluency (at least B2)",
    "Python + Javascript/Typescript.",
    "AI Tooling like Cursor, Claude code, Copilot, ChatGPT / Gemini for day to day work.",
    "Ideal Candidate:AI-Savvy: Not necessarily AI researcher, but a developer who actively uses AI tools to code faster and better.",
    "Solid foundations in software engineering principles.",
    "Language-agnostic mindset.",
    "Familiarity with modern frontend or backend development.",
    "High learning speed and coachability.",
    "Interest in AI-assisted coding as a learning and productivity tool.",
    "Technical education and/or exposure to demanding programming contests (e.g. ICPC, Google Code Jam–style competitions, national or university-level programming Olympiads).",
    "AI fluency is not required at this level — curiosity and responsible use are."
  ],
  "salary_range": "27 USD Net per hour - B2B"
}

Scraping finished, saving results to results.txt file...
```

## Roadmap
- **Fully Local Workflow:** Integrate a local HTML-to-Markdown converter to remove dependency on JinaAI API.
- **Batch Processing:** Support for scraping multiple URLs in a single run.
- **Interactive CLI:** A user-friendly menu for managing schemas and URLs.

## License
This project is open-source and available under the MIT License.
