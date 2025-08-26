import requests
from bs4 import BeautifulSoup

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

    return soup.find_all("div")[0:10]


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
