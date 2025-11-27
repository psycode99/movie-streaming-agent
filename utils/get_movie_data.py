import json
import requests
from .credentials import rapid_api


def get_movie_data(movie: str, country_iso: str):
    url = "https://streaming-availability.p.rapidapi.com/shows/search/title"

    querystring = {"series_granularity":"show","show_type":"movie","output_language":"en", "title": movie, "country": country_iso}

    headers = {
        "x-rapidapi-key": rapid_api,
        "x-rapidapi-host": "streaming-availability.p.rapidapi.com"
    }
    full_services = {}

    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status
        data = response.json()

        if not isinstance(data, list) or not data:
            return {"Error": f"{movie} not found"}
        
        movie_data = data[0]

        streaming_options = movie_data.get("streamingOptions")
        if not streaming_options:
            return {"Streaming Options": f"No streaming options data returned for any region."}
        
        country_services = streaming_options.get(country_iso.lower())
        if not country_services:
            return {"Streaming Options": f"No streaming options available in the '{country_iso.upper()}' region at the moment."}

        for service in country_services:
            service_name = service['service']['name']
            full_services[service_name] = { 
                                        "type": service['type'],
                                        "link": service['link'],
                                        }
            
    # Handle connection errors
    except requests.exceptions.RequestException as e:
        print(f"Connection/Request Error: {e}")
        return {"Error": "A network or connection error occurred while contacting the API."}
        
    # Handle API errors 
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
        return {"Error": f"API returned an HTTP error: {e.response.status_code}."}
        
    # Handle JSON parsing errors 
    except (json.JSONDecodeError, TypeError, IndexError) as e:
        print(f"Data Processing Error: {e}")
        return {"Error": "Failed to parse or process data from the API response."}

    return full_services