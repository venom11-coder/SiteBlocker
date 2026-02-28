
#Constants for blocker module
#

# app/config.py
HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"

MARKER_BEGIN = "# BEGIN FOCUSSHIELD"
MARKER_END = "# END FOCUSSHIELD"

# Daily schedule (24h). Final target: 08:00 -> 23:00
BLOCK_START_HOUR = 20
BLOCK_START_MINUTE = 00

BLOCK_END_HOUR = 22
BLOCK_END_MINUTE = 00


BLOCKLIST = [
    # YouTube
    "youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be",
    "youtube-nocookie.com", "www.youtube-nocookie.com",
    "ytimg.com", "i.ytimg.com",

    # Facebook
    "facebook.com", "www.facebook.com", "m.facebook.com", "fb.com", "www.fb.com", "fbcdn.net",

    # Instagram
    "instagram.com", "www.instagram.com", "m.instagram.com", "cdninstagram.com",

    # Poki
    "poki.com", "www.poki.com",

    # Lichess
    "lichess.org", "www.lichess.org", "lichess1.org",

    # Netflix
    "netflix.com", "www.netflix.com", "flxso.net",     
     "netflix.com", "https://www.netflix.com/ca/", "www.netflix.com/ca/"

     # X / Twitter
     "twitter.com", "www.twitter.com",
     "x.com", "www.x.com",

     # Game stores
     "store.steampowered.com",
     "epicgames.com", "www.epicgames.com",

     # Discord
     "discord.com", "www.discord.com",  
     "discord.gg",

     # Amazon
     "amazon.ca", "www.amazon.ca",
     "amazon.com", "www.amazon.com",

     # tiktok
        "tiktok.com", "www.tiktok.com",
]
