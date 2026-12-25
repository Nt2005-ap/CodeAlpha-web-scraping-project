# CodeAlpha - Web Scraping & EDA Project

## Task 1 - Web Scraping
- Website: books.toscrape.com
- Tools Used: Python, Requests, BeautifulSoup, Pandas
- Scraped 200 books data - Title, Price, Rating, Availability
- File: books_dataset.csv

## Task 2 - Exploratory Data Analysis (EDA)
- Tools Used: Python, Pandas, Matplotlib
- Total Books Analyzed: 200
- Data Cleaning: Removed £ symbol from Price and converted to float
- Graphs Created:
    1. graph_rating.png - Number of Books by Rating
    2. graph_price.png - Price Distribution

## Key Findings
- One Star rating has highest count - 49 books
- Most books are priced between £15 to £55
- Data is well balanced across all ratings

  ## Task 3 - Data Visualization

- Tools Used: Python, Pandas, Matplotlib, Seaborn
- File: visualization2.py
- Total Books Analyzed: 200
- Average Price: £34.8

### Graphs Created:
1. graph1_rating_bar.png - Books by Rating
2. graph2_price_histogram.png - Price Distribution
3. graph3_availability_pie.png - Availability of Books
4. graph4_rating_price_box.png - Price by Rating

### Key Findings:
- 100% books are In Stock
- Maximum books are of One Rating (49 books)
- There is no strong relation between Price and Rating, an expensive book does not mean a good rating

### How to Run:
pip install pandas matplotlib seaborn
python visualization2.py

## Author
Nandan Tiwari - CSE Data Science

