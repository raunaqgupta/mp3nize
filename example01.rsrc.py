{'application':{'type':'Application',
          'name':'Template',
    'backgrounds': [
    {'type':'Background',
          'name':'bgTemplate',
          'title':'Standard Template with File->Exit menu',
          'size':(478, 348),
          'style':['resizeable'],

        'menubar': {'type':'MenuBar',
         'menus': [
             {'type':'Menu',
             'name':'menuFile',
             'label':'&File',
             'items': [
                  {'type':'MenuItem',
                   'name':'menuFileExit',
                   'label':'E&xit',
                   'command':'exit',
                  },
              ]
             },
         ]
     },
         'components': [

{'type':'Button', 
    'name':'btDelete', 
    'position':(113, 259), 
    'label':u'Delete', 
    },

{'type':'Button', 
    'name':'btUpdate', 
    'position':(31, 259), 
    'label':u'Update', 
    },

{'type':'StaticBox', 
    'name':'boxCover', 
    'position':(265, 45), 
    'size':(189, 205), 
    'label':u'Cover', 
    },

{'type':'Image', 
    'name':'imageCover', 
    'position':(285, 77), 
    'size':(150, 150), 
    'backgroundColor':(255, 255, 255, 255), 
    'file':'', 
    },

{'type':'TextField', 
    'name':'tfDuration', 
    'position':(78, 215), 
    'size':(56, -1), 
    },

{'type':'StaticText', 
    'name':'labelDuration', 
    'position':(30, 220), 
    'text':u'Duration', 
    },

{'type':'TextField', 
    'name':'tfTrackNumber', 
    'position':(101, 185), 
    'size':(33, -1), 
    },

{'type':'StaticText', 
    'name':'labelTrackNumber', 
    'position':(30, 190), 
    'text':u'Track Number', 
    },

{'type':'TextField', 
    'name':'tfGenre', 
    'position':(70, 155), 
    'size':(165, -1), 
    },

{'type':'StaticText', 
    'name':'labelGenre', 
    'position':(30, 160), 
    'text':u'Genre', 
    },

{'type':'TextField', 
    'name':'tfAlbum', 
    'position':(70, 125), 
    'size':(165, -1), 
    },

{'type':'StaticText', 
    'name':'labelAlbum', 
    'position':(30, 130), 
    'text':u'Album', 
    },

{'type':'TextField', 
    'name':'tfArtist', 
    'position':(70, 95), 
    'size':(165, -1), 
    },

{'type':'StaticText', 
    'name':'labelArtist', 
    'position':(30, 100), 
    'text':u'Artist', 
    },

{'type':'TextField', 
    'name':'tfTitle', 
    'position':(70, 65), 
    'size':(165, -1), 
    },

{'type':'StaticBox', 
    'name':'boxMeta', 
    'position':(10, 45), 
    'size':(242, 205), 
    'label':u'Meta', 
    },

{'type':'StaticText', 
    'name':'labelTitle', 
    'position':(30, 70), 
    'text':u'Title', 
    },

{'type':'Button', 
    'name':'btBrowse', 
    'position':(310, 10), 
    'label':u'Browse..', 
    },

{'type':'TextField', 
    'name':'tfPath', 
    'position':(10, 10), 
    'size':(295, -1), 
    },

] # end components
} # end background
] # end backgrounds
} }
