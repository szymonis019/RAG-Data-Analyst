# RAG-Data-Analyst

Aplikacja **Gemini Data Analyst** to proste i intuicyjne narzędzie pozwalające analizować dane z plików CSV i Excel przy użyciu modelu **Google Gemini 2.5 Flash**.  Użytkownik może wgrać plik, zadać pytanie dotyczące zawartych w nim danych, a aplikacja zwróci analizę oraz - jeśli to zasadne - kod (Python/SQL), który mógłby wygenerować takie wyniki.

---

## ✨ Funkcje aplikacji

- 📂 Obsługa plików **CSV** i **XLSX**
- 🔍 Automatyczna detekcja separatorów `,` i `;` oraz kodowania
- 🧠 Wykorzystanie modelu **Gemini** do zaawansowanej analizy danych
- 📊 Podgląd pierwszych wierszy i pełnego pliku (CSV)
- 🛠 Generowanie kodu analizującego dane (Pandas/SQL)
- 🛡 Czytelna obsługa błędów
- 🖥 Wygodny interfejs graficzny oparty na **Gradio**

---

## 📦 Wymagania

- Python **3.10+**
- Zainstalowane biblioteki:
        - gradio
        - pandas
        - python-dotenv
        - google-genai
        - openpyxl
- Plik `.env` z kluczem API: GEMINI_API_KEY="klucz API"

## 📘 Jak używać?

1. Wgraj plik CSV lub Excel
2. Wpisz zapytanie, np.: „Podaj sumę sprzedaży dla każdej kategorii.”
3. Kliknij Analizuj dane
4. Odbierz opisową analizę + opcjonalny kod (Python / SQL)

## 📄 Interfejs

![Opis obrazu](images/img1.png)