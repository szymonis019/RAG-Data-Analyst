import gradio as gr
import pandas as pd
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY nie znaleziony w pliku .env.")

client = genai.Client(api_key=GEMINI_API_KEY)
model_name = "gemini-2.5-flash"


def analyze_data_with_gemini(file_path, user_query):
    """
    Główna funkcja analityczna. Ładuje plik, próbuje odczytu z separatorem ',' oraz ';', 
    buduje prompt i wywołuje API Gemini.
    """
    if file_path is None:
        return " Proszę najpierw wgrać plik CSV lub Excela."
    if not user_query:
        return " Proszę wprowadzić zapytanie do danych."

    df = None
    
    try:
        if file_path.lower().endswith('.csv'):
            try:
                df = pd.read_csv(file_path, encoding='utf-8')
            except pd.errors.ParserError:
                df = pd.read_csv(file_path, encoding='utf-8', sep=';')

            if df.shape[1] <= 1:
                try:
                    df = pd.read_csv(file_path, encoding='latin-1', sep=';')
                except Exception:
                    return " Błąd wczytywania CSV: Sprawdź, czy plik nie jest uszkodzony lub używa nietypowego separatora/kodowania."

        elif file_path.lower().endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            return "Wspierane są tylko pliki CSV i Excel."

        data_preview = df.head().to_markdown(index=False)
        full_data_csv = df.to_csv(index=False)

        system_instruction = (
            "Jesteś ekspertem analitykiem danych. Otrzymujesz plik CSV w formie ciągu znaków."
            "Twoim zadaniem jest wykonanie analizy zgodnie z zapytaniem użytkownika. "
            "Użyj dostarczonych danych jako jedynego źródła. Zawsze odpowiadaj w języku polskim. "
            "Najpierw podaj wynik analizy w przystępny sposób. "
            "Następnie podaj w osobnej sekcji, np. w bloku kodu Pythona (Pandas) lub SQL, "
            "kod, który by taką analizę wykonał. Nie generuj kodu, jeśli analiza jest zbyt prosta."
        )

        user_prompt = (
            f"Oto dane do analizy (UWAGA: Plik ma {df.shape[0]} wierszy i {df.shape[1]} kolumn):\n\n---\n"
            f"SCHEMAT DANYCH (5 pierwszych wierszy):\n{data_preview}\n---\n"
            f"PEŁNE DANE (format CSV):\n{full_data_csv}\n"
            f"Moje zapytanie do tych danych to: {user_query}"
        )

        response = client.models.generate_content(
            model=model_name,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction
            )
        )
        
        return response.text

    except genai.errors.APIError as api_e:
        return f" Wystąpił błąd API Gemini. Sprawdź, czy Twój klucz API jest poprawny i czy nie przekroczyłeś limitu żądań. Szczegóły: **{api_e}**"
    except Exception as e:
        print(f"BŁĄD WEWNĘTRZNY I SZCZEGÓŁOWY: {e}")
        return f"Wystąpił nieznany błąd podczas przetwarzania: **{type(e).__name__}**: {e}. Sprawdź konsolę terminala, by zobaczyć szczegóły błędu."

with gr.Blocks(title="Gemini Data Analyst (Simple)") as demo:
    gr.Markdown("# Prosty Analizator Danych z Gemini i Gradio")
    gr.Markdown("Wgraj plik (CSV/XLSX) i zadaj pytanie dotyczące danych.")


    status_output = gr.Markdown(value="Witaj! Gotowy do analizy.", label="Status Aplikacji")

    with gr.Row():
        file_input = gr.File(label="Krok 1: Wgraj plik CSV lub Excel", file_types=[".csv", ".xlsx"])
        query_input = gr.Textbox(label="Krok 2: Twoje zapytanie do danych", placeholder="np. 'Jaka jest średnia cena dla kategorii A?'")

    submit_btn = gr.Button("Krok 3: Analizuj Dane", variant="primary")
    output_text = gr.Markdown(label="Odpowiedź Agentki Gemini")

    submit_btn.click(
        fn=lambda: " Trwa wczytywanie danych i wysyłanie zapytania do Gemini...", 
        outputs=status_output, 
        show_progress=False
    ).then(
        fn=analyze_data_with_gemini,
        inputs=[file_input, query_input],
        outputs=output_text
    ).then(
        fn=lambda: " Analiza zakończona! Sprawdź wynik poniżej.",
        outputs=status_output,
        show_progress=False
    )

if __name__ == "__main__":
    print(" Aplikacja Gradio została uruchomiona.")
    demo.launch()