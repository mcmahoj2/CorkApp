import requests
from bs4 import BeautifulSoup
import re

def scrape_info( url: str ) -> BeautifulSoup:

    # Send a GET request to the webpage
    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to retrieve the webpage")
        return None

    # Parse the webpage content
    soup = BeautifulSoup(response.text, 'html.parser')

    # Extract event details (Update selectors as needed)
    # event_name = soup.find('h1', class_='event-title')
    # location = soup.find('div', class_='event-location')
    # date = soup.find('span', class_='event-date')
    # time = soup.find('span', class_='event-time')
    # Get text content and strip extra whitespace
    # event_details = {
    #     'name': event_name.get_text(strip=True) if event_name else 'Not found',
    #     'location': location.get_text(strip=True) if location else 'Not found',
    #     'date': date.get_text(strip=True) if date else 'Not found',
    #     'time': time.get_text(strip=True) if time else 'Not found'
    # }

    # Pull out a tags and search them for strings of words.
    # Will pull out some junk but can embed and maybe use to
    # find headlines???

    content = soup.find('main',class_='mod-pancakes').find_all('a')

    pattern = r'"((?:(?!https)[^"])*)"'
    text = [re.findall(pattern, str(div))[0] for div in content if len(re.findall(pattern, str(div))[0].split(" ")) > 2]
    # Use these headlines to search for articles, make chunks of these and maybe
    # do an LLM call to parse HTML? Or do manual/package RAG?

    for _ in text[:50]:
        print(_)

    return None

# from sentence_transformers import SentenceTransformer

# embedding_model = SentenceTransformer("All-MiniLM-L6-V2")
# example_texts = [
#     "The quick brown fox",
#     "jumps over the lazy dog"
# ]

# embedding = embedding_model.encode(example_texts)
# print(embedding.shape)

def main() -> None:
    # Example usage
    url = "https://www.corkbeo.ie/" # Replace with the actual event page URL
    info = scrape_info(url)
    if info:
        for entry in info:
            print("-"*10)
            print(entry)

if __name__ == '__main__':
    main()
