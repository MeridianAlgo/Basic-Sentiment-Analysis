"""Stock News Sentiment Analyzer using FinBERT."""

from transformers import pipeline
from typing import List, Dict


def load_model():
    """Load the financial sentiment model (FinBERT)."""
    print("Loading FinBERT model... (this may take a minute the first time)")
    return pipeline("sentiment-analysis", model="ProsusAI/finbert")


def get_headlines() -> List[str]:
    """Collect headlines from user input."""
    print("Stock News Sentiment Analyzer")
    print("Enter headlines (one per line). Type 'done' when finished.\n")
    headlines = []
    while True:
        text = input("Headline: ").strip()
        if text.lower() == "done":
            break
        if text:
            headlines.append(text)
    return headlines


def analyze_headlines(sentiment_pipeline, headlines: List[str]) -> List[Dict[str, any]]:
    """Analyze headlines and return sentiment results."""
    if not headlines:
        print("\nNo headlines entered. Exiting.")
        return []

    results = []
    print("\nAnalyzing stock news sentiment:\n")
    print("-" * 80)

    for i, headline in enumerate(headlines, 1):
        result = sentiment_pipeline(headline)[0]
        label = result["label"]
        score = result["score"] * 100

        sentiment_data = {
            "headline": headline,
            "sentiment": label,
            "confidence": score,
        }
        results.append(sentiment_data)

        print(f"{i}. Headline: {headline}")
        print(f"   Sentiment: {label.upper()} | Confidence: {score:.1f}%\n")

    print("-" * 80)
    print_summary(results)
    return results


def print_summary(results: List[Dict[str, any]]) -> None:
    """Print sentiment analysis summary."""
    if not results:
        return

    sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}
    for result in results:
        sentiment = result["sentiment"].lower()
        sentiment_counts[sentiment] += 1

    total = len(results)
    print(f"\nSummary ({total} headlines analyzed):")
    pos_pct = sentiment_counts["positive"] / total * 100
    neg_pct = sentiment_counts["negative"] / total * 100
    neu_pct = sentiment_counts["neutral"] / total * 100
    print(f"  Positive: {sentiment_counts['positive']} ({pos_pct:.1f}%)")
    print(f"  Negative: {sentiment_counts['negative']} ({neg_pct:.1f}%)")
    print(f"  Neutral:  {sentiment_counts['neutral']} ({neu_pct:.1f}%)")


def main():
    """Main entry point."""
    sentiment_pipeline = load_model()
    headlines = get_headlines()
    analyze_headlines(sentiment_pipeline, headlines)


if __name__ == "__main__":
    main()
