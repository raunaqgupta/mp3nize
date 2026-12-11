{'application':{'type':'Application',
          'name':'Template',
    'backgrounds': [
    {'type':'Background',
          'name':'bgTemplate',
          'title':'Standard Template with File->Exit menu',
          'size':(400, 300),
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

{'type':'MultiColumnList', 
    'name':'mclFiles', 
    'position':(12, 42), 
    'size':(370, 195), 
    'backgroundColor':(255, 255, 255, 255), 
    'columnHeadings':[], 
    'font':{'faceName': u'Tahoma', 'family': 'sansSerif', 'size': 8}, 
    'items':[], 
    'maxColumns':20, 
    'rules':1, 
    },

{'type':'Button', 
    'name':'btBrowse', 
    'position':(310, 10), 
    'size':(70, -1), 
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
