from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Indic-Legal GPT API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api")
def root():
    return {"status": "ok", "service": "Indic-Legal GPT API"}

@app.get("/api/preview")
def preview():
    return {
        "original": "property dispute inheritance rights under Hindu law",
        "translated_preview": "property dispute inheritance rights under Hindu law"
    }

@app.get("/api/search")
def search():
    return {
        "query": "demo",
        "lang": "en",
        "results": [
            {
                "title": "State of Haryana v. Bhajan Lal",
                "court": "Supreme Court",
                "year": 1990,
                "ratio": "Guidelines for quashing proceedings",
                "score": 0.94
            },
            {
                "title": "Maneka Gandhi v. Union of India",
                "court": "Supreme Court",
                "year": 1978,
                "ratio": "Life and liberty include dignity",
                "score": 0.89
            }
        ]
    }

@app.get("/api/summarize")
def summarize():
    return {
        "language": "en",
        "summary_lines": [
            "Facts: Property dispute with inheritance issue.",
            "Issue: Whether the claimant has succession rights.",
            "Ratio: Similar precedent supports the claim.",
            "Holding: Relief depends on local amendments.",
            "Applicability: Verify jurisdiction and latest law."
        ]
    }