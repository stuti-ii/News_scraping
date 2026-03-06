import requests
from bs4 import BeautifulSoup
import json


def collect_news(site_url):

    print("Scraping:", site_url)

    keywords = ["election", "vote", "voters", "ballot","poll", "candidate", "campaign", "democracy", "government"]

    visited = set()
    articles_data = []

    try:
        response = requests.get(site_url)
        text = BeautifulSoup(response.text, "html.parser")

        all_links = text.find_all("a")

        for link in all_links:

            title = link.get_text(strip=True)
            href = link.get("href")

            if not href or not title:
                continue

            if href.startswith("/"):
                href = site_url + href

            if href in visited:
                continue

            if any(k in title.lower() for k in keywords):

                visited.add(href)

                try:
                    article_page = requests.get(href)
                    article_soup = BeautifulSoup(article_page.text, "html.parser")

                    paragraphs = article_soup.find_all("p")

                    content = ""

                    for p in paragraphs[:5]:
                        content += p.get_text() + "\n"

                    article = {
                        "title": title,
                        "url": href,
                        "content": content.strip()
                    }

                    articles_data.append(article)

                except:
                    continue

    except:
        print("Failed to access website")

    file_name = site_url.replace("https://", "").split(".")[0] + "_articles.json"

    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(articles_data, f, indent=4, ensure_ascii=False)

    print("Saved data to", file_name, "\n")


def main():

    news_sites = [
        "https://kathmandupost.com/politics"
        "https://english.ratopati.com",
        "https://thehimalayantimes.com"
    ]

    for site in news_sites:
        collect_news(site)


if __name__ == "__main__":
    main()   
    
