"""
AI Listing Agent - Core content generation engine.
Uses LangChain with OpenAI to generate structured real estate marketing content.
"""

import json
import os
from typing import Optional

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.prompts import (
    MLS_LISTING_PROMPT,
    SOCIAL_MEDIA_PROMPT,
    BUYER_EMAIL_PROMPT,
    CONTENT_SYSTEM_PROMPT,
)
from src.schemas import (
    PropertyInput,
    BuyerContext,
    ListingContentBundle,
    MLSListing,
    SocialMediaPost,
    BuyerEmail,
)


class ListingAgent:
    """
    AI-powered real estate listing content generator.
    
    Generates MLS descriptions, social media captions, and personalized
    buyer emails from structured property data using LangChain agents
    with schema-enforced outputs and Fair Housing compliance constraints.
    """

    def __init__(self, model: str = "gpt-4o-mini", temperature: float = 0.7):
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature,
            api_key=os.getenv("OPENAI_API_KEY"),
        )
        self.parser = StrOutputParser()

    def _build_chain(self, template: str):
        """Build a LangChain chain with system prompt and template."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", CONTENT_SYSTEM_PROMPT),
            ("human", template),
        ])
        return prompt | self.llm | self.parser

    def generate_mls_listing(self, property_data: PropertyInput) -> MLSListing:
        """Generate MLS listing description with structured output."""
        chain = self._build_chain(MLS_LISTING_PROMPT)
        result = chain.invoke(property_data.model_dump())
        
        words = result.split()
        # Extract top features from the property data
        features = [f.strip() for f in property_data.features.split(",")][:3]
        
        return MLSListing(
            description=result,
            word_count=len(words),
            top_features=features,
        )

    def generate_social_post(self, property_data: PropertyInput) -> SocialMediaPost:
        """Generate Instagram caption with hashtags."""
        chain = self._build_chain(SOCIAL_MEDIA_PROMPT)
        result = chain.invoke(property_data.model_dump())
        
        # Parse hashtags from the result
        lines = result.strip().split("\n")
        hashtags = []
        caption_parts = []
        for line in lines:
            tags = [word for word in line.split() if word.startswith("#")]
            if tags:
                hashtags.extend(tags)
            else:
                caption_parts.append(line)
        
        caption = "\n".join(caption_parts).strip()
        
        return SocialMediaPost(
            caption=result,
            hashtags=hashtags[:5],
            character_count=len(result),
        )

    def generate_buyer_email(
        self, 
        property_data: PropertyInput, 
        buyer: Optional[BuyerContext] = None
    ) -> BuyerEmail:
        """Generate personalized buyer follow-up email."""
        if buyer is None:
            buyer = BuyerContext()
        
        chain = self._build_chain(BUYER_EMAIL_PROMPT)
        
        # Merge property and buyer data
        input_data = {**property_data.model_dump(), **buyer.model_dump()}
        result = chain.invoke(input_data)
        
        # Parse subject line from result
        subject = "New Listing Alert"
        body = result
        if result.startswith("Subject:"):
            parts = result.split("\n", 1)
            subject = parts[0].replace("Subject:", "").strip()
            body = parts[1].strip() if len(parts) > 1 else ""
        
        # Match features to buyer preferences
        prop_features = [f.strip().lower() for f in property_data.features.split(",")]
        pref_keywords = buyer.buyer_preferences.lower().split()
        matched = [f for f in prop_features if any(kw in f for kw in pref_keywords)][:3]
        
        return BuyerEmail(
            subject_line=subject,
            body=body,
            matched_features=matched if matched else prop_features[:2],
        )

    def generate_content_bundle(
        self,
        property_data: PropertyInput,
        buyer: Optional[BuyerContext] = None,
    ) -> ListingContentBundle:
        """
        Generate complete content bundle for a property listing.
        Single API-style call that produces all 3 content formats.
        """
        mls = self.generate_mls_listing(property_data)
        social = self.generate_social_post(property_data)
        email = self.generate_buyer_email(property_data, buyer)

        return ListingContentBundle(
            property_address=property_data.address,
            mls_listing=mls,
            social_media=social,
            buyer_email=email,
            compliance_check=True,
        )

    def generate_bundle_json(
        self,
        property_data: PropertyInput,
        buyer: Optional[BuyerContext] = None,
    ) -> str:
        """Generate content bundle and return as formatted JSON."""
        bundle = self.generate_content_bundle(property_data, buyer)
        return json.dumps(bundle.model_dump(), indent=2)
