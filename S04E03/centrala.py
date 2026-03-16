import requests


def verify_task(task_name, answer, api_key, verify_url='https://hub.ag3nts.org/verify'):
    """
    Wysyła rozwiązanie zadania do Centrali

    Args:
        task_name: Nazwa zadania
        answer: Odpowiedź do weryfikacji
        api_key: Klucz API Centrali
        verify_url: URL endpointu weryfikacji (domyślnie https://hub.ag3nts.org/verify)

    Returns:
        Response object z requests
    """
    payload = {
        "apikey": api_key,
        "task": task_name,
        "answer": answer
    }

    response = requests.post(verify_url, json=payload)
    return response