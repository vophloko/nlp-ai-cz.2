import argparse
import json
import os
import requests
from lxml import html


def main():
    parser = argparse.ArgumentParser(description="Pobierz artykuły z listy HTML.")
    parser.add_argument(
        "-i",
        "--input",
        default="helpers/lista_artykulow.html",
        help="Ścieżka do pliku wejściowego HTML",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="artykuly.json",
        help="Ścieżka do pliku wyjściowego JSON",
    )
    parser.add_argument(
        "-l", "--limit", type=int, default=5, help="Limit liczby artykułów do pobrania"
    )

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Błąd: Plik wejściowy '{args.input}' nie istnieje.")
        return

    print(f"Wczytywanie linków z: {args.input}")

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            content = f.read()
            tree = html.fromstring(content)
    except Exception as e:
        print(f"Błąd podczas wczytywania pliku: {e}")
        return

    links = tree.xpath('//a[contains(@class, "default-teaser__link")]/@href')

    unique_links = []
    seen = set()
    for link in links:
        if link not in seen:
            unique_links.append(link)
            seen.add(link)

    print(f"Znaleziono {len(unique_links)} unikalnych linków.")

    articles = []
    count = 0

    for link in unique_links:
        if args.limit > 0 and count >= args.limit:
            break

        print(
            f"Pobieranie ({count + 1}/{args.limit if args.limit > 0 else len(unique_links)}): {link}"
        )

        try:
            response = requests.get(link)
            response.raise_for_status()

            article_tree = html.fromstring(response.content)

            title_nodes = article_tree.xpath(
                "//h1[@part='Title TextBox'][not(contains(text(), 'Redakcja poleca:'))]"
            )
            title = (
                title_nodes[0].text_content().strip() if title_nodes else "Brak tytułu"
            )

            lead_nodes = article_tree.xpath("//*[@data-lead]")
            paragraph_nodes = article_tree.xpath("//*[@data-paragraph]")

            text_parts = []

            for node in lead_nodes:
                text_parts.append(node.text_content().strip())

            for node in paragraph_nodes:
                text_parts.append(node.text_content().strip())

            full_text = "\n".join(filter(None, text_parts))

            articles.append({"title": title, "content": full_text})

            count += 1

        except Exception as e:
            print(f"Błąd podczas pobierania {link}: {e}")

    print(f"Zapisywanie {len(articles)} artykułów do pliku: {args.output}")

    try:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(articles, f, ensure_ascii=False, indent=4)
        print("Gotowe.")
    except Exception as e:
        print(f"Błąd podczas zapisywania pliku: {e}")


if __name__ == "__main__":
    main()
