# 🏠 AI Listing Agent

An AI-powered real estate content pipeline that generates MLS listing descriptions, social media captions, and personalized buyer outreach emails from structured property data — all from a single API call.

Built with **LangChain**, **OpenAI GPT-4o**, and **FastAPI**. Designed for high-producing real estate agents who need consistent, compliant, conversion-optimized content at scale.

## How It Works

```
Property Data (JSON) → LangChain Agent → 3 Content Formats → Structured JSON Output
                                │
                    ┌───────────┼───────────┐
                    ▼           ▼           ▼
              MLS Listing   Instagram    Buyer Email
              Description    Caption    (Personalized)
```

**Single input, three outputs.** Feed in property details and an optional buyer profile — get back a complete content bundle ready for marketing workflows.

## Features

- **Multi-format content generation** — MLS descriptions, social media posts, and personalized emails from one property input
- **Schema-enforced outputs** — Pydantic models validate every generated piece for consistent downstream processing
- **Fair Housing compliance** — Prompt-level constraints prevent discriminatory language per FHA guidelines
- **Tone & brand controls** — Configurable prompt templates for luxury, professional, or conversational voice
- **Buyer personalization** — Email generation matches property features to buyer preference profiles
- **REST API** — FastAPI server with `/generate` endpoint for integration into CRM or automation workflows

## Quick Start

```bash
# Clone and install
git clone https://github.com/trungprofile/ai-listing-agent.git
cd ai-listing-agent
pip install -r requirements.txt

# Set your OpenAI API key
cp .env.example .env
# Edit .env with your key

# Run the CLI demo
python demo.py

# Or start the API server
uvicorn src.server:app --reload
```

## API Usage

### Generate Full Content Bundle

```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "property_data": {
      "address": "4521 Preston Ridge Lane, Plano, TX 75024",
      "price": 485000,
      "bedrooms": 4,
      "bathrooms": 3.0,
      "sqft": 2850,
      "year_built": 2019,
      "property_type": "Single Family",
      "features": "open concept kitchen, quartz countertops, 3-car garage, smart home system",
      "neighborhood": "West Plano - top-rated Frisco ISD, near Legacy West"
    },
    "buyer": {
      "buyer_name": "Sarah Chen",
      "buyer_preferences": "modern construction, good school district, open floor plan"
    }
  }'
```

### Sample Output

<details>
<summary>Click to expand full JSON response</summary>

```json
{
  "property_address": "4521 Preston Ridge Lane, Plano, TX 75024",
  "mls_listing": {
    "description": "Welcome to 4521 Preston Ridge Lane, a stunning 2019-built residence in the heart of West Plano. This 4-bedroom, 3-bathroom home spans 2,850 square feet of thoughtfully designed living space, featuring an open concept kitchen with premium quartz countertops, a whole-home smart system, and an expansive 3-car garage...",
    "word_count": 117,
    "top_features": ["open concept kitchen", "quartz countertops", "3-car garage"]
  },
  "social_media": {
    "caption": "✨ Just listed in West Plano! 4BD/3BA beauty with an open concept kitchen, smart home tech, and a 3-car garage. Minutes from Legacy West and top-rated Frisco ISD schools...",
    "hashtags": ["#PlanoTX", "#JustListed", "#DFWRealEstate", "#WestPlano", "#DreamHome"],
    "character_count": 312
  },
  "buyer_email": {
    "subject_line": "A Home That Checks Your Boxes in West Plano",
    "body": "Hi Sarah,\n\nI wanted to reach out about a new listing I think you'll love at 4521 Preston Ridge Lane in West Plano...",
    "matched_features": ["open concept kitchen", "3-car garage", "smart home system"]
  },
  "compliance_check": true
}
```

</details>

## Project Structure

```
ai-listing-agent/
├── src/
│   ├── agent.py        # Core ListingAgent class with LangChain chains
│   ├── prompts.py      # Prompt templates with compliance constraints
│   ├── schemas.py      # Pydantic models for input/output validation
│   └── server.py       # FastAPI REST endpoints
├── demo.py             # CLI demo script
├── sample_output.json  # Example generated output
├── requirements.txt
├── .env.example
└── README.md
```

## Architecture

| Component | Role |
|-----------|------|
| `ListingAgent` | Orchestrates LangChain chains for each content type |
| `prompts.py` | Template library with FHA compliance rules baked into system prompts |
| `schemas.py` | Pydantic models enforce structured output — no free-form text escapes validation |
| `server.py` | FastAPI wrapper for CRM/webhook integration |

## Tech Stack

- **LangChain** — LLM orchestration, prompt management, chain composition
- **OpenAI GPT-4o-mini** — Content generation (swappable to GPT-4o, Claude, or local models)
- **FastAPI** — REST API with auto-generated OpenAPI docs
- **Pydantic v2** — Schema validation for both inputs and AI outputs

## License

MIT
