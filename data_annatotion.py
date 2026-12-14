import requests
from bs4 import BeautifulSoup


def print_unicode_grid(doc_url: str) -> None:
    # 1. Fetch the published Google Doc content
    resp = requests.get('https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub')
    resp.raise_for_status()
    html = resp.text

    # 2. Parse HTML with BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")

    # Find the first table (the doc is assumed to have the data in a table)
    table = soup.find("table")
    if table is None:
        raise ValueError("No table found in the document")

    # 3. Extract all cell texts in order
    cells = [td.get_text(strip=True) for td in table.find_all("td")]
    if len(cells) < 3:
        raise ValueError("Table does not contain enough data")

    # First three entries are the headers: "x-coordinate", "Character", "y-coordinate"
    values = cells[3:]

    # 4. Group into triples: (x, char, y)
    points = []
    max_x = 0
    max_y = 0

    # values = ["0", "█", "0", "0", "█", "1", ...]
    for i in range(0, len(values), 3):
        if i + 2 >= len(values):
            break  # incomplete triple at the end, just ignore

        x_text = values[i]
        char   = values[i + 1]
        y_text = values[i + 2]

        # Ensure x and y are integers
        if not (x_text.lstrip('-').isdigit() and y_text.lstrip('-').isdigit()):
            continue

        x = int(x_text)
        y = int(y_text)

        points.append((char, x, y))
        max_x = max(max_x, x)
        max_y = max(max_y, y)

    if not points:
        raise ValueError("No valid character data found in the document")

    # 5. Build a 2D grid filled with spaces
    width = max_x + 1
    height = max_y + 1
    grid = [[' ' for _ in range(width)] for _ in range(height)]

    # 6. Place characters in the grid
    for char, x, y in points:
        grid[y][x] = char

    # 7. Print the grid (use a fixed-width font to see the picture)
    for row in grid:
        print(''.join(row))


if __name__ == "__main__":
    # Replace this with the actual published Google Doc URL
    url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
    print_unicode_grid(url)
