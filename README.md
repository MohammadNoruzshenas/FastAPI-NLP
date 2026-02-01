# Smart NLP Analyzer (FastAPI + spaCy)

This is a powerful and fast Text Analysis API built with Python, FastAPI, and spaCy. It provides endpoints for Sentiment Analysis, Named Entity Recognition (NER), and Language Detection.

## Features

-   **Sentiment Analysis**: Determine if a text is Positive, Negative, or Neutral.
-   **Entity Extraction**: Identify people, organizations, dates, and locations from text.
-   **Language Detection**: Detect the language of the input text.
-   **High Performance**: Built on top of Starlette and Pydantic.
-   **Swagger UI**: Interactive API documentation automatically generated at `/docs`.

## Technology Stack

-   **FastAPI**: Modern, fast (high-performance) web framework for building APIs.
-   **spaCy**: Industrial-strength Natural Language Processing in Python.
-   **TextBlob**: Used for Sentiment Analysis.
-   **langdetect**: Port of Google's language-detection library to Python (for robust offline detection).
-   **Uvicorn**: Lightning-fast ASGI server implementation.

## Installation

1.  **Clone the repository** (if downloaded from GitHub):
    ```bash
    git clone <repository-url>
    cd FastAPI_NLP
    ```

2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python -m venv venv
    # Windows:
    .\venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Download Language Model**:
    The app requires the English language model for spaCy. run:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## Usage

1.  **Run the Server**:
    To start the specialized Uvicorn server for development:
    ```bash
    uvicorn app.main:app --reload
    ```

2.  **Access the API**:
    Open your browser and navigate to:
    `http://127.0.0.1:8000`

3.  **Explore Documentation**:
    Go to `http://127.0.0.1:8000/docs` to see the interactive Swagger UI where you can try out the endpoints directly.

## API Endpoints

### 1. Sentiment Analysis
-   **URL**: `/analyze/sentiment`
-   **Method**: `POST`
-   **Body**: `{"text": "I love Python programming!"}`

### 2. Entity Extraction
-   **URL**: `/analyze/entities`
-   **Method**: `POST`
-   **Body**: `{"text": "Apple is looking at buying U.K. startup for $1 billion"}`

### 3. Language Detection
-   **URL**: `/analyze/language`
-   **Method**: `POST`
-   **Body**: `{"text": "Bonjour tout le monde"}`

## Contributing
Feel free to open issues or submit pull requests if you have ideas for improvement!
