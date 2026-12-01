
from ddgs import DDGS
import time


def search_web(query, max_results=5):

    print(f"\n[TOOL: WEB SEARCH] Original query: {query}")

    # Search queries used for automatic recovery
    queries = [
        query,
        "latest artificial intelligence news and breakthroughs 2026",
        "2026 AI research developments agentic AI frontier models",
        "Stanford AI Index 2026 artificial intelligence"
    ]

    errors = []

    for attempt, search_query in enumerate(queries, start=1):

        try:
            print(
                f"\n[WEB SEARCH] Attempt {attempt}: "
                f"{search_query}"
            )

            # Deliberately induced failure for testing recovery.
            # Set SIMULATE_SEARCH_FAILURE=1 to enable it.
            import os

            if (
                os.getenv("SIMULATE_SEARCH_FAILURE") == "1"
                and attempt == 1
            ):
                raise TimeoutError(
                    "Simulated web search timeout for testing recovery."
                )

            results = list(
                DDGS().text(
                    search_query,
                    max_results=max_results
                )
            )

            search_results = []

            for item in results:

                search_results.append({
                    "title": item.get("title", ""),
                    "url": item.get("href", ""),
                    "snippet": item.get("body", "")
                })

            if search_results:

                print(
                    f"[WEB SEARCH] Successfully found "
                    f"{len(search_results)} results."
                )

                if attempt > 1:
                    print(
                        "[RECOVERY SUCCESS] Search succeeded "
                        "after a previous failed attempt."
                    )

                return search_results

            print("[WEB SEARCH] No results found. Retrying...")

        except Exception as error:

            errors.append(str(error))

            print(
                f"[WEB SEARCH ERROR] Attempt {attempt}: "
                f"{error}"
            )

            if attempt < len(queries):
                print("[RECOVERY] Trying another search query...")
                time.sleep(1)

    raise RuntimeError(
        "Web search failed after all attempts. Details: "
        + "; ".join(errors)
    )
