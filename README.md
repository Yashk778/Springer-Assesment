# Employee Sentiment Analysis

Analysis of 2,191 internal emails from 10 Enron employees to assess sentiment, engagement, and flight risk.

## Project Structure

```
employee-sentiment-analysis/
├── data/
│   ├── test_labeled.csv          # Labeled dataset (sentiment column)
│   ├── test_scored.csv           # With numeric score column
│   ├── monthly_scores.csv        # Monthly scores per employee
│   ├── top3_positive.csv         # Top 3 positive employees per month
│   ├── top3_negative.csv         # Top 3 negative employees per month
│   └── flight_risks.csv          # Flagged flight risk employees
├── Notebooks/
│   ├── step1_sentiment_labeling.ipynb
│   ├── step2_eda.ipynb
│   ├── step3_monthly_scoring.ipynb
│   ├── step4_employee_ranking.ipynb
│   ├── step5_flight_risk.ipynb
│   └── step6_regression_model.ipynb
├── visualizations/
│   ├── eda_01_sentiment_distribution.png
│   ├── eda_02_employee_sentiment_breakdown.png
│   ├── eda_03_monthly_trend.png
│   ├── eda_04_message_length.png
│   ├── eda_05_activity_patterns.png
│   ├── eda_06_negative_spikes.png
│   ├── task4_overall_ranking.png
│   ├── task5_flight_risk.png
│   ├── task6_correlation.png
│   └── task6_model_performance.png
├── main_analysis.ipynb           # All 6 tasks in one notebook
├── README.md
└── .env.example
```

## Setup & Usage

```bash
pip install pandas numpy matplotlib seaborn scikit-learn vaderSentiment jupyter
```

**Option A — Run everything at once:**
```bash
jupyter notebook main_analysis.ipynb
```

**Option B — Run individual task notebooks** (in Notebooks/ folder, in order):
```bash
jupyter notebook Notebooks/step1_sentiment_labeling.ipynb
```

## Methodology

| Task | Method |
|------|--------|
| Sentiment Labeling | VADER on combined Subject + body text |
| EDA | Distribution, trend, length, activity pattern analysis |
| Monthly Scoring | Positive=+1, Neutral=0, Negative=-1, summed per month |
| Ranking | Per-month sort descending/ascending with alphabetical tiebreak |
| Flight Risk | Rolling 30-day window, flag if 4+ negatives |
| Regression | LinearRegression with 5 engineered features, 80/20 split |

---

## Key Findings

### Top 3 Most Positive Employees (Overall)
| Rank | Employee |
|------|----------|
| 1 | Kayne Coulter |
| 2 | John Arnold |
| 3 | Eric Bass |

### Top 3 Most Negative Employees (Overall)
| Rank | Employee |
|------|----------|
| 1 | Rhonda Denton |
| 2 | Bobette Riner |
| 3 | Patti Thompson |

### Flight Risk Employees (4+ negatives in any 30-day window)
| Employee | Window Start | Window End | Negative Count |
|----------|-------------|-----------|----------------|
| Sally Beck | 2011-09-01 | 2011-10-01 | 5 |
| Bobette Riner | 2011-04-01 | 2011-05-01 | 4 |
| Eric Bass | 2011-05-01 | 2011-06-01 | 4 |
| John Arnold | 2010-06-01 | 2010-07-01 | 4 |
| Johnny Palmer | 2010-03-01 | 2010-04-01 | 4 |
| Kayne Coulter | 2010-05-01 | 2010-06-01 | 4 |
| Patti Thompson | 2011-08-01 | 2011-09-01 | 4 |

**7 out of 10 employees** flagged — indicates systemic engagement issues.

## Recommendations
1. Immediate HR check-ins with all 7 flagged flight risk employees
2. Priority attention for Sally Beck (highest negative concentration)
3. Investigate negative spike months for environmental/organizational causes
4. Consider a deeper NLP model (BERT/RoBERTa) for more accurate sentiment classification
