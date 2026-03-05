# This app scrap data from Tonaton.com

# Importing Libraries
import requests
import lxml
import csv
from bs4 import BeautifulSoup

header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}

base_url = "https://tonaton.com/c_houses-apartments-for-rent?page={}"

with open("rental_data.csv", "w", encoding="utf-8", newline="") as file_csv:
    writer = csv.writer(file_csv)
    writer.writerow(["name","location","tags","price","url"])

    # looping through the pages for listing
    for page in range(1, 1000):

        print(f"Scraping page {page}...")
        url = base_url.format(page)
        response = requests.get(url, headers=header)

        if response.status_code != 200:
            print("Stopping - page not found")
            break
        
        # creating beautifulsoup
        soup = BeautifulSoup(response.text, "lxml")
        
        # main container
        house_div = soup.find_all('div', class_="product__container flex")

        if not house_div:
            print("No more listings found.")
            break
        
        # main container    
        for house in house_div:
            try:
                property_name = house.find('p', class_="product__description").text.strip()
                location = house.find('p', class_="product__location").text.strip()
                tags = house.find('div', class_="product__tags flex wrap").text.strip().split(" ")
                price = house.find('span', class_="product__title").text.replace("GH₵ ","").strip()
                relative_link = house.find('a', href=True).get("href")
                link = "https://tonaton.com" + relative_link

                writer.writerow([property_name, location, tags, price, link])

            except AttributeError:
                continue