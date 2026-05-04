# Leaf Disease Detection

A local web app for detecting visible leaf diseases from uploaded plant images. The project combines a Streamlit frontend, a FastAPI backend, and a Groq-powered vision model to return disease status, severity, confidence, symptoms, possible causes, and treatment suggestions.

## Demo

![Leaf Disease Detection Demo](Media/video.gif)

## Features

- Upload leaf images from the browser with instant preview.
- Analyze images through a FastAPI endpoint.
- Return structured disease details, including severity and confidence score.
- Show symptoms, likely causes, and treatment recommendations in the UI.
- Download a plain-text analysis report.
- Run locally with separate frontend and backend services.

## Tech Stack

- Python
- Streamlit
- FastAPI
- Uvicorn
- Groq API
- Pillow
- Requests

## Project Structure

```text
.
|-- main.py                 # Streamlit web interface
|-- app.py                  # FastAPI backend service
|-- utils.py                # Image conversion and detector helper functions
|-- test_api.py             # Simple API test script
|-- requirements.txt        # Python dependencies
|-- vercel.json             # Optional FastAPI deployment config
|-- .env.example            # Environment variable template
|-- .streamlit/
|   `-- config.toml         # Streamlit configuration
|-- Leaf Disease/
|   |-- main.py             # Core AI leaf disease detector
|   `-- config.py           # Configuration helper
`-- Media/
    |-- video.gif
    `-- brown-spot-4 (1).jpg
```

## Requirements

- Python 3.8 or newer
- Groq API key
- Git, if you want to push the project to GitHub

Create a Groq API key from the Groq console, then keep it in a local `.env` file. Do not commit `.env` to GitHub.

## Environment Variables

Copy `.env.example` to `.env` and fill in your key:

```env
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=meta-llama/llama-4-scout-17b-16e-instruct
MODEL_TEMPERATURE=0.3
MAX_COMPLETION_TOKENS=1024
```

Only `GROQ_API_KEY` is required. The other values are optional.

## Local Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Start the backend:

```powershell
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Start the frontend in a second terminal:

```powershell
python -m streamlit run main.py --server.port 8501
```

Open the app:

```text
http://127.0.0.1:8501
```

API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### GET `/health`

Checks whether the backend is running and whether `GROQ_API_KEY` is configured.

Example response:

```json
{
  "status": "ok",
  "groq_api_key_configured": true
}
```

### POST `/disease-detection-file`

Uploads an image file and returns disease analysis.

Example PowerShell request:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/disease-detection-file" `
  -H "accept: application/json" `
  -F "file=@Media/brown-spot-4 (1).jpg"
```

## Streamlit Backend URL

By default, `main.py` connects to the local backend:

```text
http://127.0.0.1:8000
```

For deployment, set `LEAF_API_URL` to the public URL of your FastAPI backend.

```env
LEAF_API_URL=https://your-api-domain.example.com
```

## Testing

Run the API test script after the backend is running:

```powershell
python test_api.py
```

You can also test the backend health endpoint:

```powershell
curl.exe http://127.0.0.1:8000/health
```

## Deployment Notes

This project can be deployed in different ways:

- Deploy `app.py` as the API backend on a Python-friendly host.
- Deploy `main.py` on Streamlit Community Cloud or another Streamlit host.
- Set `GROQ_API_KEY` on the backend host.
- Set `LEAF_API_URL` on the Streamlit host so the frontend knows where the backend lives.

The included `vercel.json` is for an optional FastAPI deployment on Vercel. If you deploy somewhere else, update or remove that file based on the target platform.

## Preparing For GitHub

This project ignores `.env`, virtual environments, Python caches, logs, and local error files. Before pushing, make sure no secret keys are present in tracked files.

Typical first push flow:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` and `YOUR_REPOSITORY_NAME` with your own GitHub details.

## License

This project is available under the MIT License. See [LICENSE](LICENSE) for details.

## Maintainer

Maintained by Sunchikala Bharath Simha Rao.
