# Stock Sentiment Analyzer

Simple tool using Hugging Face to analyze financial news sentiment for stocks.
Built for learning Python + ML.

## Project Goal
Build a small Python script that:
- Takes a stock ticker (e.g. "AAPL", "TSLA")
- Analyzes sample financial news headlines
- Uses a pre-trained model to predict if each headline is **positive**, **negative**, or **neutral** for the stock
- Prints nice results (with confidence scores)

This teaches:
- Installing & using Hugging Face
- Loading pre-trained models
- Basic text processing
- Git workflow (create repo → commit → push)

**Recommended Model** (as of Jan 2026):  
Use `ProsusAI/finbert` — it's specifically trained for financial text and does great on stock news (positive / negative / neutral).

Alternative easy & fast one: `mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis` (lighter & faster).

## Step-by-Step Tasks for Your Intern (Give Him This List Exactly)

### **Task 1: Setup Environment & Git Repo** (1-2 hours)
1. Create a new folder on your computer called `stock-sentiment-analyzer` 
2. Open terminal/command prompt inside that folder
3. Run: `git init` 
4. Create a file called `README.md` with this text:
   ```
   # Stock Sentiment Analyzer
   Simple tool using Hugging Face to analyze financial news sentiment for stocks.
   Built for learning Python + ML.
   ```
5. Create a file called `requirements.txt` with:
   ```
   transformers
   torch   # or tensorflow if you prefer
   ```
6. Run: `pip install -r requirements.txt` 
7. Create an empty file called `main.py` 
8. Commit everything:
   ```
   git add .
   git commit -m "Initial project setup: README, requirements, empty main.py"
   ```
9. Create a new GitHub repo called `stock-sentiment-analyzer` (don't add README)
10. Push: follow GitHub instructions to link & push (remote add + push)

### **Task 2: Write the Basic Sentiment Script** (2-4 hours)
In `main.py`, write code that does this:

```python
# main.py
from transformers import pipeline

# Load the financial sentiment model (only once!)
print("Loading FinBERT model... (this may take a minute the first time)")
sentiment_pipeline = pipeline("sentiment-analysis", model="ProsusAI/finbert")

# Sample financial headlines (you can add more!)
headlines = [
    "Apple reports record quarterly profits and announces new iPhone",
    "Tesla stock plunges 12% after Elon Musk controversial tweet",
    "Amazon faces antitrust lawsuit from FTC",
    "NVIDIA beats earnings expectations, stock surges 8%",
    "The market is stable today with minor fluctuations"
]

print("\nAnalyzing stock news sentiment:\n")
for headline in headlines:
    result = sentiment_pipeline(headline)[0]  # returns list with 1 dict
    label = result['label']          # e.g. 'positive', 'negative', 'neutral'
    score = result['score'] * 100    # convert to percentage
    print(f"Headline: {headline}")
    print(f"Sentiment: {label} (Confidence: {score:.1f}%)\n")
```

Run it with: `python main.py` 

It should print nice output!

### **Task 3: Make It Interactive** (1-2 hours – bonus if time)
Add this at the top so user can input their own headlines:

```python
print("Stock News Sentiment Analyzer")
print("Enter headlines (one per line). Type 'done' when finished.\n")

headlines = []
while True:
    text = input("Headline: ").strip()
    if text.lower() == 'done':
        break
    if text:
        headlines.append(text)

# then do the for loop analysis on headlines
```

### **Task 4: Polish & Push to GitHub** (30-60 min)
1. Add comments to your code explaining what each part does
2. Update README.md with:
   - Project description
   - How to install & run
   - Example output screenshot (optional but nice)
3. Commit & push:
   ```
   git add .
   git commit -m "Complete basic stock sentiment analyzer with FinBERT"
   git push origin main
   ```
4. (Bonus) Create a requirements.txt update if needed, and maybe add a `.gitignore` for `__pycache__` etc.

### **Task 5: Final Deliverable** (Tell him to do this)
- Share the GitHub repo link with you
- Run the script live (show you in terminal or record a 30-sec video)
- Explain in 2-3 sentences: "What did the model think about AAPL news? Why is this useful for trading?"

This whole project should take 1-2 days max for a Python-knowing beginner. It's 100% doable without prior ML experience, but he'll learn a ton about modern AI tools.

If he gets stuck → tell him to Google "huggingface pipeline sentiment-analysis example" or ask you/ChatGPT for specific errors.

Let me know when he finishes — I can give the next level task (e.g. add real news fetching via API or integrate with your Fin.AI model)! 🚀
