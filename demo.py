"""
CLI demo for AI Listing Agent.
Run: python demo.py
"""

import json
from src.agent import ListingAgent
from src.schemas import SAMPLE_PROPERTY, SAMPLE_BUYER


def main():
    print("=" * 70)
    print("  AI LISTING AGENT - Real Estate Content Generator")
    print("=" * 70)
    print()
    print(f"  Property: {SAMPLE_PROPERTY.address}")
    print(f"  Price: ${SAMPLE_PROPERTY.price:,} | {SAMPLE_PROPERTY.bedrooms}bd/{SAMPLE_PROPERTY.bathrooms}ba | {SAMPLE_PROPERTY.sqft:,} sqft")
    print(f"  Buyer: {SAMPLE_BUYER.buyer_name}")
    print()
    print("-" * 70)
    print("  Generating content bundle...")
    print("-" * 70)
    print()

    agent = ListingAgent()
    bundle = agent.generate_content_bundle(SAMPLE_PROPERTY, SAMPLE_BUYER)

    # MLS Listing
    print("📋 MLS LISTING DESCRIPTION")
    print("-" * 40)
    print(bundle.mls_listing.description)
    print(f"\n  Word count: {bundle.mls_listing.word_count}")
    print(f"  Top features: {', '.join(bundle.mls_listing.top_features)}")
    print()

    # Social Media
    print("📱 INSTAGRAM CAPTION")
    print("-" * 40)
    print(bundle.social_media.caption)
    print(f"\n  Hashtags: {' '.join(bundle.social_media.hashtags)}")
    print(f"  Characters: {bundle.social_media.character_count}")
    print()

    # Buyer Email
    print("✉️  BUYER FOLLOW-UP EMAIL")
    print("-" * 40)
    print(f"Subject: {bundle.buyer_email.subject_line}")
    print()
    print(bundle.buyer_email.body)
    print(f"\n  Matched features: {', '.join(bundle.buyer_email.matched_features)}")
    print()

    # Compliance
    print("=" * 70)
    print(f"  ✅ Fair Housing Compliance: {'PASSED' if bundle.compliance_check else 'FAILED'}")
    print("=" * 70)

    # Also save as JSON
    with open("sample_output.json", "w") as f:
        json.dump(bundle.model_dump(), f, indent=2)
    print("\n  Full JSON output saved to sample_output.json")


if __name__ == "__main__":
    main()
