# Parallelized Web Scraper (Python)

A Python-based web scraper that retrieves and parses multiple web pages concurrently using multithreading.

This project demonstrates how parallel execution significantly improves web scraping performance.

## 🔹 Features
- Concurrent HTTP requests using ThreadPoolExecutor
- HTML parsing with BeautifulSoup
- Custom headers to avoid 403 errors
- Error handling for failed requests
- Extracts hyperlinks from target pages

## 🔹 Technologies Used
- Python
- Requests
- BeautifulSoup (bs4)
- Concurrent Futures (ThreadPoolExecutor)

## 🔹 How It Works
- Sends HTTP requests in parallel
- Parses HTML responses
- Extracts all anchor (`<a>`) links
- Displays collected URLs

## 🔹 How to Run
```bash
python ParallelizedWebScraper.py
```

## ⚠️ Disclaimer

This project is intended for educational purposes only.

Always respect websites' robots.txt and terms of service.
