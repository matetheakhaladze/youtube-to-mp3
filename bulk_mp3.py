r"""
Bulk YouTube -> MP3 converter (for audio you have the rights/permission to use).

Usage:
    python bulk_mp3.py                    # reads links.txt, saves to ./mp3
    python bulk_mp3.py my_links.txt       # custom links file
    python bulk_mp3.py links.txt -o D:\Client_Audio -q 320 --no-number

links.txt: one URL per line (videos or playlists). Lines starting with # are ignored.
Needs: pip install -U yt-dlp   and   ffmpeg on PATH
"""
import argparse
import shutil
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    sys.exit("yt-dlp missing. Run:  pip install -U yt-dlp")


def read_links(path: Path) -> list[str]:
    if not path.exists():
        sys.exit(f"Links file not found: {path}")
    links = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            links.append(line)
    if not links:
        sys.exit(f"No links in {path}")
    return links


def main():
    ap = argparse.ArgumentParser(description="Bulk convert YouTube links to MP3")
    ap.add_argument("links", nargs="?", default="links.txt", help="text file with one URL per line")
    ap.add_argument("-o", "--out", default="mp3", help="output folder (default: ./mp3)")
    ap.add_argument("-q", "--quality", default="320", help="MP3 bitrate kbps (default 320)")
    ap.add_argument("--no-number", action="store_true", help="don't prefix files with 01, 02, ...")
    args = ap.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found on PATH. Install it (Windows: winget install ffmpeg) and reopen the terminal.")

    links = read_links(Path(args.links))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    ok, failed = [], []
    for i, url in enumerate(links, 1):
        prefix = "" if args.no_number else f"{i:02d} - "
        opts = {
            "format": "bestaudio/best",
            "outtmpl": str(out / f"{prefix}%(title).80s.%(ext)s"),
            "restrictfilenames": False,
            "windowsfilenames": True,       # safe names on Windows / FAT32 drives
            "noplaylist": False,
            "ignoreerrors": False,
            "quiet": True,
            "no_warnings": True,
            "postprocessors": [
                {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": args.quality},
                {"key": "FFmpegMetadata"},
            ],
        }
        print(f"[{i}/{len(links)}] {url}")
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = (info or {}).get("title", url)
            print(f"    done: {title}")
            ok.append(url)
        except Exception as e:
            print(f"    FAILED: {e}")
            failed.append(url)

    print(f"\nFinished: {len(ok)} ok, {len(failed)} failed -> {out.resolve()}")
    if failed:
        (out / "failed.txt").write_text("\n".join(failed), encoding="utf-8")
        print(f"Failed links saved to {out / 'failed.txt'} (re-run with that file to retry)")


if __name__ == "__main__":
    main()
