# CodeAlpha Data Analytics Internship - Task 2: Exploratory Data Analysis (EDA)

## Overview
This project explores the dataset collected in Task 1 (1,000 books scraped from [Books to Scrape](https://books.toscrape.com)). The goal is to understand the structure of the data, check its quality, answer meaningful questions, test a hypothesis and detect outliers.

## Files
| File | Description |
|------|-------------|
| `eda_analysis.py` | Full EDA script (pandas, matplotlib, seaborn, scipy) |
| `books_dataset.csv` | Dataset from Task 1 |
| `eda_summary.txt` | Full text output of the analysis |
| `eda_charts/` | 6 charts produced by the script |

## Dataset Structure
- **1,000 rows, 6 columns:** title, price_gbp, rating, in_stock, url, category.
- **Missing values:** none.
- **Duplicate rows:** 0 (1 duplicated title, a different book with the same name).
- **Data issues:** no prices <= 0 and no ratings outside 1-5.

## Questions and Findings

### 1. How are prices distributed?
Prices range from 10.00 to 59.99 GBP. Mean is 35.07 and median is 35.98, so the distribution is fairly symmetric with no heavy tail.

![Price distribution](eda_charts/01_price_distribution.png)

### 2. How are star ratings distributed?
Ratings are spread almost evenly: 1 star (226), 2 stars (196), 3 stars (203), 4 stars (179), 5 stars (196). No rating dominates.

![Rating distribution](eda_charts/02_rating_distribution.png)

### 3. Which categories have the most books?
The dataset has 50 categories. The largest are Default (152), Nonfiction (110), Sequential Art (75), Add a comment (67) and Fiction (65).
Note: "Default" and "Add a comment" look like generic placeholder categories on the website rather than real genres, so they should be treated with care in any genre-level analysis.

![Top categories](eda_charts/03_top_categories.png)

### 4. Which categories have the highest average price? (categories with 10+ books)
Travel (39.79 GBP, 11 books) and Fantasy (39.59 GBP, 48 books) are the highest. The differences between categories are small compared to the overall spread of prices (std = 14.45), so they should be read as a trend, not a strong effect. Travel has only 11 books, so its average is less reliable.

![Average price by category](eda_charts/04_category_avg_price.png)

### 5. Hypothesis: higher-rated books are more expensive
- H0: there is no relationship between price and rating.
- Average price per rating is almost flat (34.56 to 36.09 GBP).
- Pearson correlation = 0.028, Spearman correlation = 0.029.
- **Conclusion:** the correlation is very weak, so price and rating are practically unrelated. H0 is kept.

![Price by rating](eda_charts/05_price_by_rating.png)

### 6. Availability
All 1,000 books are in stock, so this column carries no information for further analysis.

## Outliers
Using the IQR method, the normal price range is -15.92 to 85.48 GBP. **No price outliers were found.**

![Price outliers](eda_charts/06_price_outliers.png)

## Key Takeaways
- The dataset is clean and complete.
- Price and rating are independent in this data.
- Category sizes are very unbalanced, and some categories are placeholders.
- The `in_stock` column is constant and can be dropped.

## How to Run
```bash
pip install pandas matplotlib seaborn scipy
python eda_analysis.py
```
Place `books_dataset.csv` in the same folder. Charts are saved to `eda_charts/` and the text report to `eda_summary.txt`.

## Next Steps
The same dataset is used for the Data Visualization task (dashboard).

---
Built as part of the CodeAlpha Data Analytics Internship.
