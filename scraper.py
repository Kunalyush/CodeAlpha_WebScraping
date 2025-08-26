import requests
from bs4 import BeautifulSoup
import csv

# Web page ka URL jahan se data scrape karna hai
# Hum yahan Amazon India ke "Best Sellers in Books" page ka example le rahe hain.
url = "https://www.amazon.in/gp/bestsellers/books"

# Headers set karte hain taaki website ko lage ki hum ek normal browser se access kar rahe hain
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# 1. Requests library se URL ka data fetch karte hain
response = requests.get(url, headers=headers)

# 2. BeautifulSoup se HTML data ko parse karte hain
soup = BeautifulSoup(response.content, 'html.parser')

# 3. Web page se books ka data nikalte hain
# Har book 'li' tag ke andar hai jiska class 'a-carousel-card' hai
books = soup.find_all('li', class_='a-carousel-card')

# 4. CSV file banate hain aur header likhte hain
with open('amazon_best_sellers.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Rank', 'Title', 'Author', 'Rating', 'Number of Ratings'])

    # Har book ke liye data nikalte hain
    for book in books:
        try:
            # Rank
            rank = book.find('span', class_='zg-bdg-text').text.strip('#')
            
            # Title
            title = book.find('div', class_='p13n-sc-truncate-desktop-type2').text.strip()
            
            # Author
            author_tag = book.find('div', class_='a-row a-size-small')
            author = author_tag.text.strip() if author_tag else 'N/A'
            
            # Rating
            rating_tag = book.find('span', class_='a-icon-alt')
            rating = rating_tag.text.split()[0] if rating_tag else 'N/A'
            
            # Number of Ratings
            num_ratings_tag = book.find('span', class_='a-size-small')
            num_ratings = num_ratings_tag.text.strip().replace(',', '') if num_ratings_tag else 'N/A'

            # Data ko CSV file mein likhte hain
            writer.writerow([rank, title, author, rating, num_ratings])
            print(f"Scraped: Rank {rank}, Title: {title}")
            
        except AttributeError:
            # Agar koi element nahi milta, toh agle book par chale jate hain
            continue

print("Data scraping complete and saved to amazon_best_sellers.csv")