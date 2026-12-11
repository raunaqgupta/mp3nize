from mutagen.mp3 import MP3
import mutagen.id3
import Image
import StringIO
    
class ID3Stream:
    
    def __init__(self,pathname):
        
        """
        initialize an mp3 object from the provided pathname
        debug: prints version
        """
        
        self.pathname = pathname
        self.streaminfo = MP3(self.pathname)
        print self.streaminfo.info.version
    
    def getPathname(self):
        
        """
        returns file's path
        """
        
        return self.pathname        
        
    def getTitle(self):
        
        """
        return the title of the mp3
        """
        
        return str(self.streaminfo.get('TIT2'))
    
    def setTitle(self,newtitle):
        
        """
        set a new title for the mp3 object
        """
        
        self.streaminfo.tags.add(mutagen.id3.TIT2(encoding=3,text=newtitle))
        self.streaminfo.tags.save()
    
    def getArtist(self):
        return str(self.streaminfo.get('TPE1'))
        
    def setArtist(self,newartist):
        self.streaminfo.tags.add(mutagen.id3.TPE1(encoding=3,text=newartist))
        self.streaminfo.tags.save()
        
    def getAlbum(self):
        return str(self.streaminfo.get('TALB'))
        
    def setAlbum(self,newalbum):
        self.streaminfo.tags.add(mutagen.id3.TALB(encoding=3,text=newalbum))
        self.streaminfo.tags.save()
        
    def getGenre(self):
        return str(self.streaminfo.get('TCON'))
        
    def setGenre(self,newgenre):
        self.streaminfo.tags.add(mutagen.id3.TCON(encoding=3,text=newgenre))
        self.streaminfo.tags.save()
    
    def getTrackNumber(self):
        return str(self.streaminfo.get('TRCK'))
    
    def setTrackNumber(self,newtracknumber):
        self.streaminfo.tags.add(mutagen.id3.TRCK(encoding=3,text=newtracknumber))
        self.streaminfo.tags.save()
    
    def getCover(self):
        image = self.streaminfo.get('APIC:')
        if image != None:
            im = Image.open(StringIO.StringIO(image.data))
            im.thumbnail((150,150),Image.ANTIALIAS)
            im.save('cover_thumb.jpg','JPEG')
            return 'cover_thumb.jpg'
        else:
            return 'default.jpg'
    
    def getDuration(self):
        varDuration = int(self.streaminfo.info.length)
        varList = []
        varList.append(varDuration/60)
        varList.append(varDuration - 60*varList[0])
        strDuration = '%s:%s' %(varList[0],varList[1])
        return strDuration
    
    def getList(self,attributes):
        tracklist = []
        
        for attr in attributes:
            if attr == 'album':
                tracklist.append(self.getAlbum())
            elif attr == 'artist':
                tracklist.append(self.getArtist())
            elif attr == 'duration':
                tracklist.append(self.getDuration())
            elif attr == 'genre':
                tracklist.append(self.getGenre())
            elif attr == 'pathname':
                tracklist.append(self.getPathname())
            elif attr == 'title':
                tracklist.append(self.getTitle())
                
        return tracklist

def main():
    newmp3 = ID3Stream("ex.mp3")
    print newmp3.getTitle()
    return 0;

if __name__ == '__main__': main()
