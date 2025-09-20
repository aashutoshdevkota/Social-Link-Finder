import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor


def find_social_media_links(url, session):
    try:
        full_url = url.strip()
        if not full_url.startswith("http://") and not full_url.startswith(
                "https://"):
            full_url = "https://" + full_url

        response = session.get(full_url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            social_media_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                if ('facebook.com' in href or 'instagram.com' in href
                        or 'twitter.com' in href or 'linkedin.com' in href):
                    social_media_links.append(href)

            if social_media_links:
                with open("result.txt", "a") as file:
                    file.write(f"Social media links found on {full_url}:\n")
                    for sm_link in social_media_links:
                        file.write(sm_link + "\n")
            else:
                print(f"No social media links found on {full_url}")
        else:
            print(
                f"Failed to retrieve content from {full_url}. Status code: {response.status_code}"
            )
    except Exception as e:
        print(f"An error occurred while processing {url}: {e}")


def process_urls(urls):
    with requests.Session() as session:
        with ThreadPoolExecutor(max_workers=10) as executor:
            executor.map(lambda url: find_social_media_links(url, session),
                         urls)


def main():
    try:
        with open("urls.txt", "r") as file:
            urls = file.readlines()
            urls = [
                url.strip() for url in urls
            ] 

        process_urls(urls)
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
