import spotipy
from myCreds import myCreds
myCreds = myCreds()

# set up
sp = spotipy.Spotify(auth_manager=spotipy.oauth2.SpotifyOAuth(client_id=myCreds.client_id,
                                               client_secret=myCreds.client_secret,
                                               redirect_uri=myCreds.redirect_uri,
                                               scope=["user-library-read",
                                                      "playlist-modify-public"]))


offset = sp.playlist_tracks(myCreds.mainPlaylist, fields="total")['total'] - 300 # spotipy doesn't have negative offsets, so we do this.

# delete all current songs in last300playlist 
for i in range(3):
    results = [x['item'] for x in sp.playlist_items(myCreds.mainPlaylist, limit=100, offset=i*100+offset)['items'] if x['item'] is not None]
    if len(results) > 0:
        sp.playlist_remove_all_occurrences_of_items(myCreds.last300playlist, [item['id'] for item in results])

# add the latest 300 to it
for i in range(3):
    results = [x['item'] for x in sp.playlist_items(myCreds.mainPlaylist, limit=100, offset=i*100+offset)['items'] if x['item'] is not None]
    sp.playlist_add_items(myCreds.last300playlist, [item['id'] for item in results])

