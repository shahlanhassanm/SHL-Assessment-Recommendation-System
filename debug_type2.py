import requests
from bs4 import BeautifulSoup

def debug_type2():
    url = "https://www.shl.com/solutions/products/product-catalog/?start=0&type=2"
    print(f"Fetching {url}")
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    with open('debug_type2.html', 'w', encoding='utf-8') as f:
        f.write(response.text)
    print("Saved to debug_type2.html")
    
    soup = BeautifulSoup(response.content, 'html.parser')
    titles = soup.find_all('td', class_='custom__table-heading__title')
    print(f"Found {len(titles)} titles with class 'custom__table-heading__title'")
    
    # Try finding any links in table
    all_links = soup.find_all('a')
    print(f"Total links on page: {len(all_links)}")

if __name__ == "__main__":
    debug_type2()
