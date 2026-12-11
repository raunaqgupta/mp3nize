class ConfigEditor:
    
    """Defines methods to read/write from configuration file"""
    
    def __init__(self,configfile):
        self.configfile = configfile
        self.file = open(self.configfile,'r')
        configlist = []
        self.configdict = {}
        linecount = 0
        for line in self.file.readlines():
            list = line.split(':')
            self.configdict[list[0].strip('\n').lower()] = list[1].strip('\n')
        self.file.close()
    
    def retrieve(self,attribute):
        
        """
        returns an attribute's value from the self.configdict dictionary
        """
        try:
            return self.configdict[attribute]
        except KeyError,e:
            print 'Invalid attribute:', e
    
    def insert(self,attribute,newvalue):
        
        """
        Insert/Update an attribute's value in the configuration file
        """
        
        file = open(self.configfile,'w')
        attribute = attribute.lower()
        self.configdict[attribute] = newvalue
        for entry in self.configdict:
            file.write(entry+':'+self.configdict[entry]+'\n')
        file.close()
            


if __name__ == "__main__":
    c = ConfigEditor('config.ini')
    c.insert('Version','0.3')
    c.insert('Name','Mp3nize')
    c.insert('Default','C:\\')
    print c.retrieve('version')