# Renders reel.html into golkral-reel.mp4 (45 s, 720x1280, 30 fps).
# Needs: pip install playwright && playwright install chromium ; ffmpeg on PATH.
# Run from this folder:  python film.py
import asyncio, os, pathlib, subprocess
from playwright.async_api import async_playwright

FPS, SECONDS = 30, 45
here = pathlib.Path(__file__).resolve().parent
frames = here / "frames"; frames.mkdir(exist_ok=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 720, "height": 1280})
        await pg.goto((here / "reel.html").as_uri()); await pg.wait_for_timeout(800)
        for i in range(FPS * SECONDS):
            await pg.evaluate(f"render({i / FPS})")
            await pg.screenshot(path=str(frames / f"{i:05d}.jpg"), type="jpeg", quality=92)
        await b.close()

asyncio.run(main())
subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS), "-i", str(frames / "%05d.jpg"),
                "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                "-movflags", "+faststart", str(here / "golkral-reel.mp4")], check=True)
print("Done: golkral-reel.mp4")
