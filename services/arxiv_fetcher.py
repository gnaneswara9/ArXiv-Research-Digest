import feedparser
import time

def fetch_arxiv_papers(category="cs.AI", max_results=50, start=0):
    url = (
        f"https://export.arxiv.org/api/query?"
        f"search_query=cat:{category}&start={start}&max_results={max_results}"
        f"&sortBy=submittedDate&sortOrder=descending"
    )

    feed = feedparser.parse(url)
    papers = []

    for entry in feed.entries:
        papers.append({
            "paper_id": entry.id.split('/')[-1],
            "title": entry.title.strip(),
            "authors": [a.name for a in entry.get("authors", [])],
            "summary": entry.get("summary", "").strip(),
            "published": entry.get("published", ""),
            "link": entry.get("link", ""),
        })

    # Respect arXiv rate limits (optional for automation)
    time.sleep(3)
    return papers

if __name__ == "__main__":
    papers = fetch_arxiv_papers(category="cs.AI", max_results=2)  # call the function
    for i, paper in enumerate(papers, 1):
        print(f"\nPaper {i}: {paper['title']}")
        print(f"Paper ID: {paper['paper_id']}")
        print(f"Authors: {', '.join(paper['authors'])}")
        print(f"Published: {paper['published']}")
        print(f"Link: {paper['link']}")
        print(f"Summary: {paper['summary']}")  # print first 200 chars




