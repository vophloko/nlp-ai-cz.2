# Analiza wybranych tekstów pod kątem treści (rodzaju), walencji i natężenia emocji w odniesieniu do rozpoznanych nazwanych bytów (Named Entities)

![Wyniki](wyniki.png)

## Założenia i przygotowanie danych

Wybrany nazwany byt to osoba -- polityk **Grzegorz Braun**. Teksty stanowiące artykuły zgromadzone zostały poprzez skrypt w Pythonie `pobierz_artykuly.py`, który wykonuje operacje na wcześniej skopiowanym elemencie HTML umieszczonym w pliku `lista_artykulow.html` w folderze `helpers`. Skrypt wyodrębnia linki, a następnie wchodzi w każdy z nich i pobiera treść. Treść jest pobierana poprzez manualne wskazanie atrybutów elementu identyfikującego zawartość. Poniższy zrzut ekranu prezentuje metodę ekstrakcji listy artykułów.

![Metoda ekstrakcji listy artykułów](<assets/Screenshot From 2025-12-15 22-16-03.png>)

`struktura_artykulu.html` pozwala z kolei wyłącznie na podgląd struktury wybranego artykułu -- jest to zamieszczone wyłącznie w celach dokumentacji.

## Webscraping

`pobierz_artykuly.py` może być uruchomiony z flagami. Na potrzeby projektu pobrano 40 artykułów komendą `pobierz_artykuly.py -l 40` natomiast zebrane linki do artykułów pozwalają na pobranie ostatnich 120.


## Uruchomienie i plik ipynb.

Główna część projektu została wykonana z pomocą Google Colab ze względu na wygodę i użyteczność rozwiązania. Z tego względu, aby uruchomić notatnik w poprawny sposób zalecane jest skorzystanie z tej usługi. **Dalsze wytyczne są umieszczone bezpośrednio w notatniku.**

## Wyniki w postaci PDF

`2025ZA Przetwarzanie języka naturalnego i sztuczna inteligencja.ipynb - Colab.pdf` zawiera wyniki przeprowadzonej analizy w postaci pliku PDF łącznie z ich wizualizacją, natomiast do wyświetlenia pełnych danych konieczne jest uruchomienie komórek w notatniku.