import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load environment variables from .env file
load_dotenv()

# Read GEMINI_API_KEY
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is missing from environment variables. Please check your .env file.")

# Initialize the Google GenAI client
client = genai.Client(api_key=gemini_api_key)

def analyze_business(prompt: str) -> str:
    """
    Analyzes business data or prompt using the Gemini 2.5 Flash model.

    Args:
        prompt (str): The input text containing details for the analysis.

    Returns:
        str: The generated text response from Gemini.

    Raises:
        ValueError: If the prompt is empty or invalid.
        RuntimeError: For API call failures or general exceptions.
    """
    if not prompt:
        raise ValueError("Prompt cannot be empty.")

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        if response and response.text:
            return response.text
        else:
            raise RuntimeError("API returned an empty response or response text is missing.")
    except errors.APIError as e:
        # Handle API errors gracefully
        raise RuntimeError(f"Gemini API Error: {e.message} (HTTP status: {e.code})") from e
    except Exception as e:
        # Handle general unexpected errors gracefully
        raise RuntimeError(f"Unexpected error when communicating with Gemini API: {str(e)}") from e
