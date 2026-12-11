from mutagen.id3 import ID3
from io import FileIO
audio = ID3('ex.mp3')
file = FileIO('test.jpeg','w')
list1 = audio.get('APIC:')
file.write(list1)
file.close()
