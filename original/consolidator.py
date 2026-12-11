#!/usr/bin/env python
#
#       consolidator.py
#       
#       Copyright 2009 Raunaq <raunaq@raunaq-laptop>
#       
#       This program is free software; you can redistribute it and/or modify
#       it under the terms of the GNU General Public License as published by
#       the Free Software Foundation; either version 2 of the License, or
#       (at your option) any later version.
#       
#       This program is distributed in the hope that it will be useful,
#       but WITHOUT ANY WARRANTY; without even the implied warranty of
#       MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#       GNU General Public License for more details.
#       
#       You should have received a copy of the GNU General Public License
#       along with this program; if not, write to the Free Software
#       Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#       MA 02110-1301, USA.

import os
import pickle
from functions import ID3Stream

class consolidate:
	
	def __init__(self, dirpath, ext=".mp3"):
		self.ext = ext
		self.dirpath = dirpath
	
	def file_iterator(self):
		
		self.itemlist = []
		
		for iter01 in os.walk(self.dirpath):
			for fileitem in iter01[2]:
				if fileitem[-4:] == self.ext:
					path = iter01[0] + '/' + fileitem
					self.func = ID3Stream(path)
					artist = self.func.getArtist()
					album = self.func.getAlbum()
					self.itemlist.append((artist,album,path))
	
	def getitemlist(self):
		return self.itemlist
	
	def dumpfile(self):
		fileptr = open("test.txt","w")
		pickle.dump(self.itemlist,fileptr)

def main():
	obj = consolidate('/media/sda6/Music/limewire_shared')
	obj.file_iterator()
	obj.dumpfile()
	items = obj.getitemlist()
	print items
	return 0

if __name__ == '__main__': main()
