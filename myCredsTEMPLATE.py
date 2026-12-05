class myCreds:
    '''
    Put your credentials here, you can get the info by following the instructions below.
    They're originally from https://github.com/spotipy-dev/spotipy/blob/2.22.1/TUTORIAL.md but I corrected the redirect URI.
    
    Spotipy relies on the Spotify API. In order to use the Spotify API, you'll need to create a Spotify developer account.

    A. Visit the Spotify developer portal. If you already have a Spotify account,
    click "Log in" and enter your username and password. Otherwise, click
    "Sign up" and follow the steps to create an account. After you've signed in
    or signed up, you should be redirected to your developer dashboard.

    B. Click the "Create an App" button. Enter any name and description you'd
    like for your new app. Accept the terms of service and click "Create."

    C. In your new app's Overview screen, click the "Edit Settings" button and
    scroll down to "Redirect URIs." Add "http://127.0.0.1:8888/" (or any other
    port number of your choosing). Hit the "Save" button at the bottom of the
    Settings panel to return to you App Overview screen.

    D. Underneath your app name and description on the lefthand side, you'll see
    a "Show Client Secret" link. Click that link to reveal your Client Secret,
    then copy both your Client Secret and your Client ID into the class fields below.

    E. Get the IDs of your main playlist and the playlist you want to store the 
    last 300 songs in. This is easy, just click the share button on your playlist
    and copy the ID from the link. I'll use my own playlist as an example, copy
    just the section that is marked:
    
    https://open.spotify.com/playlist/14xxR31CgHFdZcw9Uy7hul?si=37df77466df74caa
                                      ^^^^^^^^^^^^^^^^^^^^^^

    F. Remove TEMPLATE from this file name.
    '''
    def __init__(self):
        self.client_id = ""
        self.client_secret = ""
        self.redirect_uri = "http://127.0.0.1:8888/"
        self.mainPlaylist = ""
        self.last300playlist = ""