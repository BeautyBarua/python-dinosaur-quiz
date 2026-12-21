import json
import random
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin
URL = "https://www.nhm.ac.uk/discover/dino-directory/name/name-az-all/gallery.html"

def fetch_html(url):
    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(request, timeout=15) as response:
            html = response.read().decode("utf-8")
        return html

    except urllib.error.HTTPError as error:
        print("HTTP Error:", error.code)
        return ""

    except urllib.error.URLError as error:
        print("Connection Error:", error.reason)
        return ""

class DinoLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            attributes = dict(attrs)
            href = attributes.get("href", "")
            if "/discover/dino-directory/" in href:
                if href.endswith(".html"):
                    if "gallery.html" not in href:
                        full_url = urljoin(URL, href)
                        if full_url not in self.links:
                            self.links.append(full_url)


class DinoProfileParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dinosaur = {}
        self.in_name = False
        self.in_dt = False
        self.in_dd = False
        self.label = ""
        self.text = ""

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.in_name = True
            self.text = ""

        elif tag == "dt":
            self.in_dt = True
            self.text = ""

        elif tag == "dd":
            self.in_dd = True
            self.text = ""

    def handle_data(self, data):
        if self.in_name or self.in_dt or self.in_dd:
            self.text += data

    def handle_endtag(self, tag):
        if tag == "h1" and self.in_name:
            self.dinosaur["name"] = self.text.strip()
            self.in_name = False

        elif tag == "dt" and self.in_dt:
            self.label = self.text.strip().rstrip(":")
            self.in_dt = False

        elif tag == "dd" and self.in_dd:
            value = " ".join(self.text.split())

            if self.label != "":
                self.dinosaur[self.label] = value
            self.in_dd = False



def clean_dinosaur(dinosaur):
    clean_data = {}
    for key, value in dinosaur.items():
        clean_key = " ".join(key.split())

        if clean_key == "Namedby":
            clean_key = "Named by"
        if clean_key == "When itlived":
            clean_key = "When it lived"
        clean_data[clean_key] = value
    fields = [
        "name",
        "Pronunciation",
        "Name meaning",
        "Type of dinosaur",
        "Length",
        "Weight",
        "Diet",
        "Teeth",
        "Food",
        "How it moved",
        "When it lived",
        "Found in",
        "Taxonomy",
        "Named by",
        "Type species"
    ]

    for field in fields:
        if field not in clean_data:
            clean_data[field] = None
    return clean_data


def test_profile_parser():
    with open("sample_profile.html", "r", encoding="utf-8") as file:
        html = file.read()

    parser = DinoProfileParser()
    parser.feed(html)
    print("\nDinosaur Information:")
    for key, value in parser.dinosaur.items():
        print(key, ":", value)


def collect_dinosaurs(links):
    dinosaurs = []
    visited = set()

    for link in links:
        if link in visited:
            continue
        visited.add(link)
        print("Downloading:", link)
        html = fetch_html(link)

        if html == "":
            print("Could not download:", link)
            continue
        parser = DinoProfileParser()
        parser.feed(html)
        dinosaur = clean_dinosaur(parser.dinosaur)
        if not dinosaur.get("name"):
            print("Missing dinosaur name:", link)
            continue
        dinosaur["url"] = link
        dinosaurs.append(dinosaur)
        print("Collected:", dinosaur["name"])
        if len(dinosaurs) == 20:
            break
    return dinosaurs

def save_dinosaurs(dinosaurs):
    with open("dinosaurs.json", "w", encoding="utf-8") as file:
        json.dump(dinosaurs, file, indent=4, ensure_ascii=False)

    print("\nSaved", len(dinosaurs), "dinosaurs to dinosaurs.json")

def main():
    html = fetch_html(URL)
    if html == "":
        print("Could not download the dinosaur gallery.")
        return
    parser = DinoLinkParser()
    parser.feed(html)
    print("Total dinosaur links:", len(parser.links))

    if len(parser.links) < 20:
        print("Not enough dinosaur links found.")
        return
    random_links = random.sample(parser.links, len(parser.links))
    dinosaurs = collect_dinosaurs(random_links)

    if len(dinosaurs) == 20:
        save_dinosaurs(dinosaurs)
    else:
        print("Only collected", len(dinosaurs), "dinosaurs.")
        print("Not enough valid profiles to save 20 dinosaurs.")

if __name__ == "__main__":
    main()
