from PythonCard import model,dialog
from mutagen.mp3 import MP3
import Image
import StringIO
from functions import ID3Stream
import example02

class example01(model.Background):

    def on_initialize(self,event):
        """
        Main program initialize function
        Creates Child Window
        Sets position and child position and visibility
        """
        print "Program Started"
        self.listWindow = model.childWindow(self,example02.example02)
        
        self.position = (100,100)
        self.listWindow.position = (500,100)
        self.listWindow.Visible = True

    def fillvalues(self,itemobject=0):
        
        if itemobject != 0:
            self.func = itemobject
            
        self.components.tfPath.text = self.func.getPathname()
        self.components.tfTitle.text = self.func.getTitle()
        self.components.tfArtist.text = self.func.getArtist()
        self.components.tfAlbum.text = self.func.getAlbum()
        self.components.tfGenre.text = self.func.getGenre()
        self.components.tfTrackNumber.text = self.func.getTrackNumber()
        self.components.tfDuration.text = self.func.getDuration()
        self.components.imageCover.file = self.func.getCover()

    def on_btBrowse_mouseClick(self,event):
        fileselect = dialog.fileDialog(self,'Open','C:\\','','*.mp3')
        if fileselect.accepted:
            path = fileselect.paths[0]
            self.func = ID3Stream(path)
            self.fillvalues()
            self.listWindow.filllistsingle(self.func)
    
    def on_btUpdate_mouseClick(self,event):
        newtitle = self.components.tfTitle.text
        self.func.setTitle(newtitle)
        self.fillvalues()
        self.listWindow.filllistsingle(self.func)

if __name__ == '__main__':
    app = model.Application(example01)
    app.MainLoop()

            
        
    
