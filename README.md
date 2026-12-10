A small command-line tool that answers questions about my CV and project notes using embeddings and the Gemini API.

## How to run
1. Install the libraries: pip install google-genai python-dotenv 
2. Create a file named .env: GEMINI_API_KEY=your_key
3. Run: python embed.tes.py

Note: cv.txt is not included in this repo. Create your own before running.

## Limitations
- Short or general questions can pick the wrong chunk, which can lead to less accurate answers.