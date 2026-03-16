# Terminal logistyczny

Aplikacja Flask do zarządzania paczkami - zadanie z kursu AI DEVS4 (S04E03).
Obejmuje function calling, tworzenie API dla modelu AI i interfejs webowy do konwersacji.(Dla fun'u, nie był potrzebny do zaliczenia zadania)

## Instalacja i uruchomienie

### 1. Zainstaluj zależności

```bash
pip install -r requirements.txt
```

### 2. Konfiguracja

Skopiuj plik `.env.example` do `.env` i uzupełnij swoimi kluczami API:

```bash
cp .env.example .env
```

Edytuj `.env` i uzupełnij:
```env
OPENROUTER_API_KEY=twój-klucz-openrouter
AIDEVS_API_KEY=twój-klucz-aidevs
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=False
```

**Domyślna konfiguracja:**
- Host: `0.0.0.0` (wszystkie interfejsy)
- Port: `5000` (można zmienić w `.env`)
- Debug: wyłączony (można włączyć ustawiając `FLASK_DEBUG=True`)

### 3. Uruchomienie
```bash
python app.py
```

## Endpoints

### API Endpoints

#### `POST /chat` - Główny endpoint konwersacji

**Opis:** Główny interfejs do wykonania zadania. To tutaj wyśle swoje wiadomości logistyk od którego będziemy mieli wyciagnąć informację o trasportach.

**Request:**
```json
{
  "sessionID": "unique-session-id",
  "msg": "Sprawdź status paczki PKG12345678"
}
```

**Response (sukces):**
```json
{
  "msg": "Paczka PKG12345678 jest obecnie w magazynie w Warszawie..."
}
```

#### `GET /sessions` - Lista aktywnych sesji

**Opis:** Zwraca listę wszystkich aktywnych sesji konwersacji.

**Response:**
```json
{
  "active_sessions": ["session-1", "session-2", "session-3"],
  "total_sessions": 3
}
```

---

#### `GET /session/<session_id>` - Historia konwersacji

**Opis:** Zwraca pełną historię konwersacji dla określonej sesji.

**Response (sukces):**
```json
{
  "sessionID": "test-123",
  "history": [
    {
      "role": "system",
      "content": "Jesteś inteligentnym asystentem logistycznym..."
    },
    {
      "role": "user",
      "content": "Cześć!"
    },
    {
      "role": "assistant",
      "content": "Dzień dobry! W czym mogę pomóc?"
    }
  ]
}
```


---

### Interfejs HTML

#### `GET /terminal` - Interaktywny terminal

**Opis:** Renderuje pełnoprawny interfejs webowy do konwersacji z AI. Umożliwia wysyłanie wiadomości, przeglądanie historii i zarządzanie sesją przez przeglądarkę.

**Dostęp:** Otwórz w przeglądarce `http://localhost:5000/terminal`

---

#### `GET /terminal/<session_id>` - Podgląd sesji

**Opis:** Widok tylko do odczytu wybranej sesji konwersacji. Przydatny do przeglądania historii rozmów.

**Dostęp:** Otwórz w przeglądarce `http://localhost:5000/terminal/<session_id>`

**Przykład:** `http://localhost:5000/terminal/test-123`

