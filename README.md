# Music Playlist Engine

A Python playlist engine implementing linked-list data structures (`Singlelinkedlist`, `Doublylinkedlist`, and `Circularsinglylinkedlist`) with `head`, `tail`, and `current` playback pointers.

## Project Files
- `music_player.py` – Contains the Song class and three linked-list implementations.
- `music_playlist_demo.py` – Demonstrates playlist operations.
- `test_playlist.py` – Contains automated tests.
- `README.md` – Project documentation.
- `Music_Playlist_Engine_Report.pdf` - Project report.

## Features
- Add and insert songs (preventing duplicate `song.id` values and validating insert indices)
- Remove songs by ID while keeping `head`, `tail`, and `current` consistent
- Case-insensitive song search by title
- Playback navigation (`next_song`, plus `previous_song` in `Doublylinkedlist`)
- In-place playlist reversal (`reverse_playlist`), display (`display_playlist`), and total duration calculation (`total_duration`)

## How to Run
Run the demo script from the project root:

```bash
python music_playlist_demo.py
```

## How to Run the Tests
Run the test script from the project root:

```bash
python test_playlist.py
```