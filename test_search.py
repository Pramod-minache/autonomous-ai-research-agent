
from tools.web_search import search_web

print("Testing the AI agent's web search tool...")

try:
    results = search_web("latest artificial intelligence developments 2026")

    print("\nSEARCH TOOL SUCCESSFUL!")
    print("Number of results:", len(results))

    for item in results:
        print("\nTitle:", item["title"])
        print("URL:", item["url"])
        print("Summary:", item["snippet"])

except Exception as error:
    print("\nSEARCH TOOL FAILED!")
    print("Error:", error)
