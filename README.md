# Mp3nize

A small MP3 tag viewer and editor I wrote in 2009, with a 2026 port to Python 3.

Pick an MP3 file or a folder of them, and Mp3nize lists each track's title, artist, album and duration, shows the cover art and lets you edit the ID3 tags.

## Run it (Python 3)

```sh
py3/run.sh                  # opens an empty window, then use Open…
py3/run.sh song.mp3         # opens one file
py3/run.sh ~/Music          # lists every MP3 in a folder
```

On first run, `run.sh` creates a virtual environment with [uv](https://docs.astral.sh/uv/) and installs `mutagen` and `pillow`. The GUI uses Tkinter.

## What's here

- `py3/`: the Python 3 / Tkinter port (`app.py`, `functions.py`, `run.sh`)
- Top level: the original 2009 Python 2 version, built with [PythonCard](http://pythoncard.sourceforge.net/) and mutagen. `example01.py` is the main window and `example02.py` the file list. `functions.py` wraps the ID3 tags, and `consolidator.py` indexes a music folder. It needs Python 2 and PythonCard, so it no longer runs on modern systems and is kept for history.
