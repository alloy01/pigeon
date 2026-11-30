import requests
from bs4 import BeautifulSoup
import pandas as pd

github_request = requests.get('https://github.com/resources/events')
github_html = github_request.text

github_soup = BeautifulSoup(github_html, 'html.parser')

github_event_soup = github_soup.find_all("div", class_="Primer_Brand__Card-module__Card__outer___FFzJY Primer_Brand__Card-module__Card--fullWidth___nh9Zq")

events = {
    "name": [],
    "desc": [],
    "setting": []
}

for event in github_event_soup:
    # append name in events
    events["name"].append((event.find("a", class_="Primer_Brand__Card-module__Card__link___LyRm6")).text)


    event_info = ((event.find("p", class_="Primer_Brand__Text-module__Text___XeGJJ Primer_Brand__Text-module__Text-font--mona-sans___a8XJD Primer_Brand__Text-module__Text--muted___rE6mh Primer_Brand__Text-module__Text--200____P1wy Primer_Brand__Text-module__Text--antialiased___TYoXS Primer_Brand__Card-module__Card__description___6RhVF")).text).split(".")

    print(event_info)
    events["desc"].append(event_info[0])
    events["setting"].append(event_info[1])

df = pd.DataFrame(events)
print(df)