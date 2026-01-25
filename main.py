from transformers import pipeline

def load_model():# Load the financial sentiment model (only once!)
    print("Loading FinBERT model... (this may take a minute the first time)")
    return pipeline("sentiment-analysis", model="ProsusAI/finbert")

def get_headlines():    #Collect headlines from user input. User types one headline per line, and types 'done' to finish.
    print("Stock News Sentiment Analyzer")
    print("Enter headlines (one per line). Type 'done' when finished.\n")
    headlines = []
    while True:
        text = input("Headline: ").strip()
        if text.lower() == 'done':
            break
        if text:
            headlines.append(text)
    return headlines

# headlines = [
#     "Apple reports record quarterly profits and announces new iPhone",
#     "Tesla stock plunges 12% after Elon Musk controversial tweet",
#     "Amazon faces antitrust lawsuit from FTC",
#     "NVIDIA beats earnings expectations, stock surges 8%",
#     "The market is stable today with minor fluctuations",
#     "Dow Jones Futures: Trump Threatens 100% Canada Tariff, Government Shutdown Ahead? Tesla, Microsoft, Meta, Apple Earnings Loom",
#     "My 2025 Amazon Investment Prediction Was Early, But Now Is a Genius Time to Buy the Stock",
# ]


def analyze_headlines(sentiment_pipeline, headlines): #Analyze each headline with FinBERT and print sentiment + confidence.
    if not headlines:
        print("\nNo headlines entered. Exiting.")
        return

    print("\nAnalyzing stock news sentiment:\n")
    for headline in headlines:
        result = sentiment_pipeline(headline)[0]  # returns list with 1 dict
        label = result["label"]                   # positive / negative / neutral
        score = result["score"] * 100             # convert to percentage

        print(f"Headline: {headline}")
        print(f"Sentiment: {label} (Confidence: {score:.1f}%)\n")

def main():
    sentiment_pipeline = load_model()
    headlines = get_headlines()
    analyze_headlines(sentiment_pipeline, headlines)


if __name__ == "__main__":
    main()