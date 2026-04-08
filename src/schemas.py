"""
Pydantic schemas for structured output validation.
Ensures all AI-generated content conforms to expected formats.
"""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class ContentTone(str, Enum):
    PROFESSIONAL = "professional"
    CONVERSATIONAL = "conversational"
    LUXURY = "luxury"
    CASUAL = "casual"


class PropertyInput(BaseModel):
    """Input schema for property data."""
    address: str = Field(..., description="Full property address")
    price: int = Field(..., description="Listing price in USD")
    bedrooms: int = Field(..., ge=0)
    bathrooms: float = Field(..., ge=0)
    sqft: int = Field(..., gt=0, description="Total square footage")
    year_built: int = Field(..., ge=1800)
    property_type: str = Field(default="Single Family", description="e.g., Single Family, Condo, Townhouse")
    features: str = Field(..., description="Comma-separated key features")
    neighborhood: str = Field(..., description="Neighborhood name and highlights")


class BuyerContext(BaseModel):
    """Optional buyer context for personalized email generation."""
    buyer_name: str = Field(default="Valued Client")
    buyer_preferences: str = Field(default="modern homes with open floor plans")


class MLSListing(BaseModel):
    """Structured output for MLS listing description."""
    description: str = Field(..., description="MLS listing description, 150-200 words")
    word_count: int = Field(..., description="Actual word count")
    top_features: list[str] = Field(..., description="Top 3 highlighted features")


class SocialMediaPost(BaseModel):
    """Structured output for social media caption."""
    caption: str = Field(..., description="Instagram caption with emojis")
    hashtags: list[str] = Field(..., description="5 relevant hashtags")
    character_count: int = Field(..., description="Total character count")


class BuyerEmail(BaseModel):
    """Structured output for buyer follow-up email."""
    subject_line: str = Field(..., description="Email subject line")
    body: str = Field(..., description="Email body text")
    matched_features: list[str] = Field(..., description="Features matching buyer preferences")


class ListingContentBundle(BaseModel):
    """Complete content bundle for a property listing."""
    property_address: str
    mls_listing: MLSListing
    social_media: SocialMediaPost
    buyer_email: BuyerEmail
    compliance_check: bool = Field(default=True, description="Fair Housing compliance verified")


# Sample property for testing/demo
SAMPLE_PROPERTY = PropertyInput(
    address="4521 Preston Ridge Lane, Plano, TX 75024",
    price=485000,
    bedrooms=4,
    bathrooms=3,
    sqft=2850,
    year_built=2019,
    property_type="Single Family",
    features="open concept kitchen, quartz countertops, 3-car garage, smart home system, covered patio, community pool",
    neighborhood="West Plano - top-rated Frisco ISD schools, 5 min to Legacy West shopping and dining, easy access to Dallas North Tollway"
)

SAMPLE_BUYER = BuyerContext(
    buyer_name="Sarah Chen",
    buyer_preferences="modern construction, good school district, open floor plan, garage space for 2+ cars"
)
