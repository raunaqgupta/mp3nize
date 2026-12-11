import sys
import io

import mutagen.id3
from mutagen.mp3 import MP3
from PIL import Image


class ID3Stream:

    """Reads and writes ID3 tags of an mp3 file (Python 3 port of original/functions.py)"""

    def __init__(self, pathname):
        self.pathname = pathname
        self.streaminfo = MP3(self.pathname)
        if self.streaminfo.tags is None:
            self.streaminfo.add_tags()

    def getPathname(self):
        return self.pathname

    def _get(self, frame):
        return str(self.streaminfo.get(frame))

    def _set(self, frame_class, value):
        self.streaminfo.tags.add(frame_class(encoding=3, text=value))
        self.streaminfo.save()

    def getTitle(self):
        return self._get('TIT2')

    def setTitle(self, newtitle):
        self._set(mutagen.id3.TIT2, newtitle)

    def getArtist(self):
        return self._get('TPE1')

    def setArtist(self, newartist):
        self._set(mutagen.id3.TPE1, newartist)

    def getAlbum(self):
        return self._get('TALB')

    def setAlbum(self, newalbum):
        self._set(mutagen.id3.TALB, newalbum)

    def getGenre(self):
        return self._get('TCON')

    def setGenre(self, newgenre):
        self._set(mutagen.id3.TCON, newgenre)

    def getTrackNumber(self):
        return self._get('TRCK')

    def setTrackNumber(self, newtracknumber):
        self._set(mutagen.id3.TRCK, newtracknumber)

    def getCover(self, size=(150, 150)):
        """returns a PIL thumbnail of the embedded cover, or None"""
        image = self.streaminfo.get('APIC:')
        if image is None:
            return None
        im = Image.open(io.BytesIO(image.data))
        im.thumbnail(size)
        return im

    def getDuration(self):
        total = int(self.streaminfo.info.length)
        return '%d:%02d' % (total // 60, total % 60)

    def getList(self, attributes):
        getters = {
            'album': self.getAlbum,
            'artist': self.getArtist,
            'duration': self.getDuration,
            'genre': self.getGenre,
            'pathname': self.getPathname,
            'title': self.getTitle,
        }
        return [getters[attr]() for attr in attributes if attr in getters]


def main():
    newmp3 = ID3Stream(sys.argv[1] if len(sys.argv) > 1 else 'ex.mp3')
    print(newmp3.getTitle())


if __name__ == '__main__':
    main()
