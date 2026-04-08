"""
FastAPI server for AI Listing Agent.
Exposes REST endpoints for real estate content generation.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from src.agent import ListingAgent
from src.schemas import PropertyInput, BuyerContext, ListingContentBundle, SAMPLE_PROPERTY, SAMPLE_BUYER

app = FastAPI(
    title="AI Listing Agent",
    description="AI-powered real estate content generation API. Generates MLS listings, social media posts, and personalized buyer emails from property data.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = ListingAgent()


@app.get("/")
def root():
    return {
        "service": "AI Listing Agent",
        "version": "1.0.0",
        "endpoints": {
            "/generate": "POST - Generate full content bundle (MLS + social + email)",
            "/generate/mls": "POST - Generate MLS listing only",
            "/generate/social": "POST - Generate social media post only",
            "/generate/email": "POST - Generate buyer email only",
            "/demo": "GET - Run demo with sample Plano, TX property",
        },
    }


@app.post("/generate", response_model=ListingContentBundle)
def generate_content_bundle(
    property_data: PropertyInput,
    buyer: BuyerContext = BuyerContext(),
):
    """Generate complete content bundle: MLS listing + social media + buyer email."""
    try:
        return agent.generate_content_bundle(property_data, buyer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")


@app.post("/generate/mls")
def generate_mls(property_data: PropertyInput):
    """Generate MLS listing description only."""
    try:
        return agent.generate_mls_listing(property_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")


@app.post("/generate/social")
def generate_social(property_data: PropertyInput):
    """Generate social media caption only."""
    try:
        return agent.generate_social_post(property_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")


@app.post("/generate/email")
def generate_email(property_data: PropertyInput, buyer: BuyerContext = BuyerContext()):
    """Generate personalized buyer follow-up email only."""
    try:
        return agent.generate_buyer_email(property_data, buyer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")


@app.get("/demo")
def demo():
    """Run a demo generation with a sample Plano, TX property."""
    try:
        bundle = agent.generate_content_bundle(SAMPLE_PROPERTY, SAMPLE_BUYER)
        return bundle
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo failed: {str(e)}")
