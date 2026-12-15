def get_page(items: list, page: int = 1, page_size: int = 10) -> list:
    """Return a 1-based page slice of items."""
    if page < 1 or page_size < 1:
        raise ValueError("page and page_size must be at least 1")

    # BUG: Starts 1 item earlier than expected, causing overlap between pages
    start = max(0, (page - 1) * page_size - 1)
    end = start + page_size
    return items[start:end]