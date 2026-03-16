"""
Uniwersalny helper do komunikacji z AI API z obsługą function calling.
Może być używany w różnych projektach.
"""
import requests
import json


def send_chat_request(messages, model, api_key, endpoint, tools=None):
    """
    Wysyła request do AI API.

    Args:
        messages: Lista wiadomości (historia konwersacji)
        model: Nazwa modelu AI
        api_key: Klucz API
        endpoint: URL API
        tools: Lista dostępnych narzędzi (opcjonalne)

    Returns:
        Odpowiedź z API jako dict

    Raises:
        requests.RequestException: Przy błędach komunikacji
        Exception: Przy błędach API
    """
    payload = {
        "model": model,
        "messages": messages
    }
    if tools:
        payload["tools"] = tools

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    response = requests.post(endpoint, json=payload, headers=headers, timeout=60)
    response.raise_for_status()

    data = response.json()

    # Sprawdź błędy API
    if "error" in data:
        error_msg = data["error"].get("message", "Unknown error")
        raise Exception(f"API Error: {error_msg}")

    return data


def execute_tool_call(tool_call, handlers):
    """
    Wykonuje pojedyncze wywołanie narzędzia.

    Args:
        tool_call: Obiekt tool_call z API (zawiera id, function.name, function.arguments)
        handlers: Słownik {nazwa_narzędzia: funkcja_handlera}

    Returns:
        Dict z wynikiem wywołania narzędzia
    """
    function_name = tool_call["function"]["name"]
    arguments = json.loads(tool_call["function"]["arguments"])

    # Wywołaj handler
    handler = handlers.get(function_name)
    if not handler:
        return {"error": f"Unknown tool: {function_name}"}

    try:
        return handler(arguments)
    except Exception as e:
        return {"error": str(e)}


def process_tool_calls(tool_calls, handlers):
    """
    Przetwarza wszystkie wywołania narzędzi i tworzy wiadomości z wynikami.

    Args:
        tool_calls: Lista wywołań narzędzi z API
        handlers: Słownik {nazwa_narzędzia: funkcja_handlera}

    Returns:
        Lista wiadomości typu "tool" do dodania do historii
    """
    tool_messages = []

    for tool_call in tool_calls:
        result = execute_tool_call(tool_call, handlers)

        tool_messages.append({
            "role": "tool",
            "tool_call_id": tool_call["id"],
            "content": json.dumps(result, ensure_ascii=False)
        })

    return tool_messages


def chat(messages, model, api_key, endpoint, tools=None, handlers=None, max_steps=10):
    """
    Przeprowadza konwersację z AI obsługując function calling.

    Args:
        messages: Lista wiadomości (historia konwersacji)
        model: Nazwa modelu AI
        api_key: Klucz API
        endpoint: URL API
        tools: Lista dostępnych narzędzi (opcjonalne)
        handlers: Słownik {nazwa_narzędzia: funkcja_handlera} (opcjonalne)
        max_steps: Maksymalna liczba iteracji (domyślnie 10)

    Returns:
        Finalna odpowiedź tekstowa od AI

    Raises:
        Exception: Gdy przekroczono limit kroków lub wystąpił błąd API
    """
    current_messages = messages.copy()
    steps_left = max_steps

    while steps_left > 0:
        steps_left -= 1

        # Wywołaj API
        response_data = send_chat_request(
            messages=current_messages,
            model=model,
            api_key=api_key,
            endpoint=endpoint,
            tools=tools
        )

        # Pobierz wiadomość asystenta
        if "choices" not in response_data or len(response_data["choices"]) == 0:
            raise Exception("No response from API")

        assistant_message = response_data["choices"][0]["message"]

        # Sprawdź czy są wywołania narzędzi
        if assistant_message.get("tool_calls"):
            # Dodaj wiadomość asystenta z tool calls do historii
            current_messages.append(assistant_message)

            # Wykonaj wszystkie tool calls i dodaj wyniki
            tool_messages = process_tool_calls(assistant_message["tool_calls"], handlers)
            current_messages.extend(tool_messages)
        else:
            # Finalna odpowiedź tekstowa - koniec
            return assistant_message.get("content", "No content in response")

    raise Exception(f"Exceeded maximum steps ({max_steps})")
