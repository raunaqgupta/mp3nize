from PythonCard import model,dialog
from mutagen.mp3 import MP3
import os
from functions import ID3Stream

class example02(model.Background):
    
    def on_initialize(self,event):
        print 'list program started'
        self.parent = self.getParent()
        print self.parent
        self.headinglist = ['title','artist','album','duration']
        self.extcheck = '.mp3'
    
    def on_btBrowse_mouseClick(self,event):
        dirselect = dialog.directoryDialog(self,'Choose the directory','')
        if dirselect.accepted:
            self.dirpath = dirselect.path
            self.components.tfPath.text = self.dirpath
            self.components.mclFiles.items = self.filllist()
    
    def filllist(self):
        self.itemlist = []
        self.components.mclFiles.columnHeadings = self.headinglist
        
        for iter01 in os.walk(self.dirpath):
            for fileitem in iter01[2]:
                if fileitem[-4:] == self.extcheck:
                    
                    path = iter01[0] + '\\' + fileitem
                    self.func = ID3Stream(path)
                    item = self.func.getList()
                    self.itemlist.append(item)
        
        newitemlist = []
        for item in self.itemlist:
            newitemlist.append(item[1:])
        return newitemlist
    
    def filllistsingle(self,id3object):
        self.func = id3object
        self.itemlist = []
        self.components.mclFiles.columnHeadings = self.headinglist
        self.itemlist.append(self.func.getList())
        newitemlist = []
        for item in self.itemlist:
            newitemlist.append(item[1:])
        self.components.mclFiles.items = newitemlist
        
    def on_mclFiles_itemFocused(self,event):
        focuseditem = self.components.mclFiles.GetFocusedItem()
        self.func = ID3Stream(self.itemlist[focuseditem][0])
        if str(self.parent) != 'None':
            self.parent.fillvalues(self.func)

if __name__ == '__main__':
    app = model.Application(example02)
    app.MainLoop()