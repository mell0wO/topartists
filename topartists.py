import os
import time
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')
REDIRECT_URI = os.getenv('SPOTIFY_REDIRECT_URI')

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope="user-top-read"
    )
)

def get_all_top_artists(time_range='medium_term'):
    all_artists = []
    offset = 0
    limit = 50 
    
    while True:
        results = sp.current_user_top_artists(
            limit=limit,
            offset=offset,
            time_range=time_range
        )
        
        batch = results.get('items', [])
        if not batch:
            break
            
        all_artists.extend(batch)
        offset += len(batch)
        
        if len(batch) < limit:
            break
            
        time.sleep(0.1)
    
    return all_artists

separators = {
    'short_term': '\n' + '-' * 20 + 'SHORT TERM (4 weeks)' + '-' * 20,
    'medium_term': '\n' + '-' * 20 + 'MEDIUM TERM (6 months)' + '-' * 19,
    'long_term': '\n' + '-' * 20 + 'LONG TERM (all time)' + '-' * 21
}

for time_key, separator in separators.items():
    print(separator)
    
    artists = get_all_top_artists(time_range=time_key)
    print(f"\ntotal artists: {len(artists)}\n")
    
    for idx, artist in enumerate(artists, 1):
        print(f"{idx:3}. {artist['name']}")
    
    print()  