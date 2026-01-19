import requests
from typing import Optional

def get_imdb_rating(movie_title: str) -> Optional[float]:
    """
    Fetches IMDB movie rating for a given title.

    Args:
        movie_title (str): The title of the movie to fetch rating for.

    Returns:
        float or None: IMDB rating if found, otherwise None.
    """

    # Construct the URL for the IMDB API
    url = f"https://www.imdb.com/title/tt{movie_title}/"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors

        # Parse the HTML content of the page
        html = response.text
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, 'html.parser')

        # Find the rating element on the page
        rating_element = soup.find('span', {'class': 'imdbRating'})

        if rating_element:
            # Extract and return the rating value
            rating_value = rating_element.text.strip()
            try:
                return float(rating_value)
            except ValueError:
                print(f"Failed to parse IMDB rating for {movie_title}")
                return None

    except requests.RequestException as e:
        print(f"Error fetching IMDB page: {e}")

def main():
    """
    Example usage of the get_imdb_rating function.
    """

    # Test with a popular movie
    print(get_imdb_rating("tt0111161"))  # The Shawshank Redemption

if __name__ == "__main__":
    main()