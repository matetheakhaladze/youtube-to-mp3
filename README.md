# Bulk YouTube to MP3

Converts a list of YouTube links (videos or playlists) to numbered MP3 files in one go. Use it only for audio you own or have permission to use, such as tracks artists send you for edits.

## Setup (Windows)

```
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

Close and reopen the terminal after installing.

## Use

1. Paste links into `links.txt`, one per line.
2. Double-click `run.bat`, or run:

```
python bulk_mp3.py links.txt -o mp3 -q 320
```

| Option | Meaning | Default |
|---|---|---|
| `-o` | output folder | `mp3` |
| `-q` | MP3 bitrate (kbps) | `320` |
| `--no-number` | don't prefix files with 01, 02, ... | off |

Failed links are saved to `failed.txt` in the output folder so you can re-run them.
