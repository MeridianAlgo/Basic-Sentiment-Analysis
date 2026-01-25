# Stock Sentiment Analyzer

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Linting: flake8](https://img.shields.io/badge/linting-flake8-blue.svg)](https://flake8.pycqa.org/)
[![Tests](https://github.com/YOUR_USERNAME/stock-sentiment-analyzer/actions/workflows/lint.yml/badge.svg)](https://github.com/YOUR_USERNAME/stock-sentiment-analyzer/actions)

A Python tool that uses **FinBERT** (Hugging Face Transformers) to classify financial news headlines as positive, negative, or neutral sentiment.

## Features

- Real-time sentiment analysis of financial headlines
- FinBERT model fine-tuned for financial text
- Confidence scores for each prediction
- Summary statistics across multiple headlines
- Fully tested with pytest
- Type hints and linting

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/stock-sentiment-analyzer.git
cd stock-sentiment-analyzer

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Interactive Mode

```bash
python main.py
```

Then enter headlines one per line. Type `done` when finished:

```
Stock News Sentiment Analyzer
Enter headlines (one per line). Type 'done' when finished.

Headline: NVIDIA beats earnings expectations, stock surges 8%
Headline: Tesla stock plunges 12% after controversial tweet
Headline: done

Analyzing stock news sentiment:

--------------------------------------------------------------------------------
1. Headline: NVIDIA beats earnings expectations, stock surges 8%
   Sentiment: POSITIVE | Confidence: 90.8%

2. Headline: Tesla stock plunges 12% after controversial tweet
   Sentiment: NEGATIVE | Confidence: 87.3%

--------------------------------------------------------------------------------

Summary (2 headlines analyzed):
  Positive: 1 (50.0%)
  Negative: 1 (50.0%)
  Neutral:  0 (0.0%)
```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=. --cov-report=html
```

### Code Quality

```bash
# Format code with black
black main.py

# Lint with flake8
flake8 main.py

# Type checking with mypy
mypy main.py
```

## Project Structure

```
stock-sentiment-analyzer/
├── main.py                 # Main application
├── test_main.py           # Unit tests
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── README.md             # This file
└── .github/
    └── workflows/
        └── lint.yml      # CI/CD workflow
```

## How It Works

1. **Model Loading**: Uses FinBERT, a BERT model fine-tuned on financial text
2. **Headline Input**: Accepts user-provided financial news headlines
3. **Sentiment Analysis**: Classifies each headline as positive, negative, or neutral
4. **Confidence Scoring**: Returns confidence percentage for each prediction
5. **Summary Statistics**: Aggregates results across all headlines

## Model Details

- **Model**: `ProsusAI/finbert`
- **Task**: Sentiment classification
- **Labels**: Positive, Negative, Neutral
- **Framework**: Hugging Face Transformers

## Requirements

See `requirements.txt` for full list:
- transformers >= 4.30.0
- torch >= 2.0.0
- pytest >= 7.4.0
- black >= 23.0.0
- flake8 >= 6.0.0
- mypy >= 1.0.0

## License

MIT License - see LICENSE file for details

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## Troubleshooting

### Model Download Issues
The first run downloads the FinBERT model (~500MB). Ensure you have:
- Stable internet connection
- Sufficient disk space
- Proper Hugging Face cache permissions

### CUDA/GPU Issues
If you have GPU issues, the model will automatically fall back to CPU.

## Version

Current version: **v1.0.0**