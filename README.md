# Spotify Top Artists Viewer

This is a small Python app that fetches and prints your **top Spotify artists** across three different time ranges:

* Last 4 weeks (short term)
* Last 6 months (medium term)
* All time (long term)

It uses the **Spotify Web API** through the `spotipy` library.

---

## What This App Does

When you run the script, it:

1. Authenticates you with Spotify
2. Fetches your top artists for:

   * Short term
   * Medium term
   * Long term
3. Automatically handles pagination to get **all available artists**
4. Prints the full ranked list for each time range to the console

---

## How It Works (Simple Explanation)

* `spotipy` connects to Spotify using OAuth authentication
* The app requests permission to read your top artists
* Spotify returns the data in batches of 50
* The script loops through all batches until everything is collected
* Results are printed in clean, numbered lists

---

## Requirements

* Python 3.8+
* A Spotify Developer App
* These Python packages:

  * `spotipy`
  * `python-dotenv`

You can install them with:

```bash
pip install spotipy python-dotenv
```

---

## Environment Variables

Create a `.env` file in the same folder with these values:

```env
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
```

These come from your Spotify Developer Dashboard.

### Important Redirect URI Note

Spotify **may require an HTTPS redirect URI** instead of `http://localhost`.
If that happens, you can use **ngrok** to generate a temporary HTTPS address that tunnels to your local machine.

Example with ngrok:

```bash
ngrok http 8888
```

Then update your `.env` file and Spotify dashboard with the HTTPS URL ngrok gives you.

---

## How To Run

Once everything is set up, just run:

```bash
python topartists.py
```

Your browser will open once for Spotify login, then your top artists will print in the terminal.

---

## Output Example

* Separates results by time range
* Shows total artist count
* Lists artists with rankings

---

## Notes

* This app is **read-only** (it does not modify your account)
* It only accesses your top artists data
* Authentication is handled securely through Spotify
