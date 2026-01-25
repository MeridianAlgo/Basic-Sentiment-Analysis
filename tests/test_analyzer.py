"""Unit tests for Stock Sentiment Analyzer."""

from unittest.mock import Mock, patch

from src.analyzer import analyze_headlines, load_model, print_summary


class TestLoadModel:
    """Tests for load_model function."""

    @patch("src.analyzer.pipeline")
    def test_load_model_returns_pipeline(self, mock_pipeline):
        """Test that load_model returns a pipeline object."""
        mock_pipeline.return_value = Mock()
        result = load_model()
        assert result is not None
        mock_pipeline.assert_called_once_with(
            "sentiment-analysis", model="ProsusAI/finbert"
        )


class TestAnalyzeHeadlines:
    """Tests for analyze_headlines function."""

    def test_analyze_headlines_empty_list(self, capsys):
        """Test analyze_headlines with empty list."""
        mock_pipeline = Mock()
        result = analyze_headlines(mock_pipeline, [])
        assert result == []
        captured = capsys.readouterr()
        assert "No headlines entered" in captured.out

    def test_analyze_headlines_single_headline(self, capsys):
        """Test analyze_headlines with single headline."""
        mock_pipeline = Mock()
        mock_pipeline.return_value = [{"label": "positive", "score": 0.95}]

        headlines = ["NVIDIA beats earnings expectations"]
        result = analyze_headlines(mock_pipeline, headlines)

        assert len(result) == 1
        assert result[0]["headline"] == "NVIDIA beats earnings expectations"
        assert result[0]["sentiment"] == "positive"
        assert result[0]["confidence"] == 95.0

    def test_analyze_headlines_multiple_headlines(self):
        """Test analyze_headlines with multiple headlines."""
        mock_pipeline = Mock()
        mock_pipeline.side_effect = [
            [{"label": "positive", "score": 0.90}],
            [{"label": "negative", "score": 0.85}],
            [{"label": "neutral", "score": 0.72}],
        ]

        headlines = [
            "Stock surges 8%",
            "Stock plunges 12%",
            "Market stable",
        ]
        result = analyze_headlines(mock_pipeline, headlines)

        assert len(result) == 3
        assert result[0]["sentiment"] == "positive"
        assert result[1]["sentiment"] == "negative"
        assert result[2]["sentiment"] == "neutral"

    def test_analyze_headlines_confidence_conversion(self):
        """Test that confidence scores are converted to percentages."""
        mock_pipeline = Mock()
        mock_pipeline.return_value = [{"label": "positive", "score": 0.5}]

        headlines = ["Test headline"]
        result = analyze_headlines(mock_pipeline, headlines)

        assert result[0]["confidence"] == 50.0


class TestPrintSummary:
    """Tests for print_summary function."""

    def test_print_summary_empty_list(self, capsys):
        """Test print_summary with empty list."""
        print_summary([])
        captured = capsys.readouterr()
        assert captured.out == ""

    def test_print_summary_single_sentiment(self, capsys):
        """Test print_summary with single sentiment type."""
        results = [
            {"headline": "Test 1", "sentiment": "positive", "confidence": 90.0},
            {"headline": "Test 2", "sentiment": "positive", "confidence": 85.0},
        ]
        print_summary(results)
        captured = capsys.readouterr()
        assert "Summary (2 headlines analyzed)" in captured.out
        assert "Positive: 2 (100.0%)" in captured.out

    def test_print_summary_mixed_sentiments(self, capsys):
        """Test print_summary with mixed sentiments."""
        results = [
            {"headline": "Test 1", "sentiment": "positive", "confidence": 90.0},
            {"headline": "Test 2", "sentiment": "negative", "confidence": 85.0},
            {"headline": "Test 3", "sentiment": "neutral", "confidence": 72.0},
        ]
        print_summary(results)
        captured = capsys.readouterr()
        assert "Summary (3 headlines analyzed)" in captured.out
        assert "Positive: 1 (33.3%)" in captured.out
        assert "Negative: 1 (33.3%)" in captured.out
        assert "Neutral:  1 (33.3%)" in captured.out

    def test_print_summary_percentages(self, capsys):
        """Test that percentages are calculated correctly."""
        results = [
            {"headline": "Test 1", "sentiment": "positive", "confidence": 90.0},
            {"headline": "Test 2", "sentiment": "positive", "confidence": 85.0},
            {"headline": "Test 3", "sentiment": "negative", "confidence": 75.0},
            {"headline": "Test 4", "sentiment": "negative", "confidence": 80.0},
        ]
        print_summary(results)
        captured = capsys.readouterr()
        assert "Positive: 2 (50.0%)" in captured.out
        assert "Negative: 2 (50.0%)" in captured.out
