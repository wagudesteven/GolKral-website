GolKral Tips website
====================

website/            Upload this folder's 4 files to any web host (cPanel public_html,
                    Netlify, Cloudflare Pages, GitHub Pages). index.html is the page.
  index.html        The page: reel, Google Play + Telegram links, how-it-works steps.
  golkral-reel.mp4  The 45-second reel (720x1280).
  poster.jpg        Still shown before the reel plays.
  logo.jpg          GolKral logo (header, end screen, tab icon).

reel-source/        Only needed to change the reel.
  reel.html         The animated reel. Open in Chrome; in the console run render(12)
                    to see second 12. Edit text/timings here.
  film.py           Turns reel.html into golkral-reel.mp4 (needs Python, Playwright, ffmpeg).
                    Copy the new mp4 into website/ afterwards.

Links used
  Google Play: https://play.google.com/store/apps/details?id=com.golkral.smart
  Telegram:    https://t.me/golkraltips
