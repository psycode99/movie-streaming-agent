import ast
from google import genai
from .credentials import GEMINI_API_KEY
from .get_movie_data import get_movie_data

CHAT_MODEL = "gemini-2.5-flash"

def extract_list_from_ai(resp: str):
    clean = (
        resp.replace("Response:", "")
            .replace("```python", "")
            .replace("```", "")
            .strip()
    )
    return ast.literal_eval(clean)


def query_gemini(prompt: str):
    client = genai.Client(api_key=GEMINI_API_KEY)
 
    response = client.models.generate_content(
    model=CHAT_MODEL,
    contents=prompt
)
    resp = response.text
    clean_resp = extract_list_from_ai(resp)
    return clean_resp


def get_movies_from_api(movies: list[str], country_iso) -> list[dict]:
    full_movies_data = []
    for movie in movies:
        resp = get_movie_data(movie, country_iso)
        movie_data = {movie: resp}
        full_movies_data.append(movie_data)
    
    return full_movies_data