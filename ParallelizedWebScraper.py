import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from bs4 import BeautifulSoup

# Set the maximum number of parallel threads
MAX_THREADS = 10

# Define the target URLs
target_urls = [
    'https://www.wikipedia.org/'
]

# Add headers to avoid 403
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

# Function to retrieve and parse a web page
def retrieve_and_parse(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        # Extract all hyperlinks on the web page
        links = soup.find_all('a', href=True)
        extracted_data = [link['href'] for link in links]

        return extracted_data

    except Exception as e:
        print(f"Error occurred while crawling {url}: {e}")
        return None

# Create a thread pool executor
with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
    # Submit the crawling tasks to the executor
    futures = [executor.submit(retrieve_and_parse, url) for url in target_urls]

    # Process the results as they become available
    for future in as_completed(futures):
        result = future.result()
        if result:
            print(f"Extracted URLs ({len(result)}):")
            print(result[:10])  # show first 10 only
        else:
            print("Crawling task failed or returned no data")
