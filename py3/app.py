"""Mp3nize - Python 3 / Tkinter port of example01.py + example02.py

Usage: python app.py [file.mp3 | directory]
"""
import os
import sys
import tkinter as tk
from tkinter import filedialog, ttk

from PIL import ImageTk

from functions import ID3Stream

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DIR = os.path.dirname(HERE)  # the project folder
HEADINGS = ['title', 'artist', 'album', 'duration']


class TrackList(tk.Toplevel):

    """The file list window (example02)"""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title('Mp3nize - Files')
        self.geometry('520x300+560+100')
        self.paths = []

        top = ttk.Frame(self)
        top.pack(fill='x', padx=8, pady=8)
        self.path_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.path_var).pack(side='left', fill='x', expand=True)
        ttk.Button(top, text='Browse..', command=self.browse).pack(side='left', padx=(6, 0))

        self.tree = ttk.Treeview(self, columns=HEADINGS, show='headings', selectmode='browse')
        for h in HEADINGS:
            self.tree.heading(h, text=h)
            self.tree.column(h, width=110)
        self.tree.pack(fill='both', expand=True, padx=8, pady=(0, 8))
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

    def browse(self):
        dirpath = filedialog.askdirectory(parent=self, title='Choose the directory',
                                          initialdir=DEFAULT_DIR)
        if dirpath:
            self.load_directory(dirpath)

    def load_directory(self, dirpath):
        self.path_var.set(dirpath)
        self.tree.delete(*self.tree.get_children())
        self.paths = []
        for root, _dirs, files in os.walk(dirpath):
            for name in sorted(files):
                if name.lower().endswith('.mp3'):
                    self.add(ID3Stream(os.path.join(root, name)))

    def add(self, track):
        self.paths.append(track.getPathname())
        self.tree.insert('', 'end', iid=str(len(self.paths) - 1),
                         values=track.getList(HEADINGS))

    def show_single(self, track):
        """Replace the list with a single track (used after Browse / Update on the main window)"""
        self.tree.delete(*self.tree.get_children())
        self.paths = []
        self.add(track)

    def on_select(self, _event):
        selected = self.tree.selection()
        if selected:
            self.parent.fillvalues(ID3Stream(self.paths[int(selected[0])]))


class Mp3nize(tk.Tk):

    """The main tag editor window (example01)"""

    FIELDS = [('Title', 'getTitle'), ('Artist', 'getArtist'), ('Album', 'getAlbum'),
              ('Genre', 'getGenre'), ('Track Number', 'getTrackNumber'),
              ('Duration', 'getDuration')]

    def __init__(self):
        super().__init__()
        self.title('Mp3nize')
        self.geometry('480x350+100+100')
        self.func = None
        self.cover_photo = None

        top = ttk.Frame(self)
        top.pack(fill='x', padx=10, pady=10)
        self.path_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.path_var).pack(side='left', fill='x', expand=True)
        ttk.Button(top, text='Browse..', command=self.browse).pack(side='left', padx=(6, 0))

        body = ttk.Frame(self)
        body.pack(fill='both', expand=True, padx=10)

        meta = ttk.LabelFrame(body, text='Meta')
        meta.pack(side='left', fill='both', expand=True, padx=(0, 8))
        self.vars = {}
        for row, (label, _getter) in enumerate(self.FIELDS):
            ttk.Label(meta, text=label).grid(row=row, column=0, sticky='w', padx=8, pady=5)
            self.vars[label] = tk.StringVar()
            state = 'readonly' if label == 'Duration' else 'normal'
            ttk.Entry(meta, textvariable=self.vars[label], state=state).grid(
                row=row, column=1, sticky='ew', padx=8)
        meta.columnconfigure(1, weight=1)

        cover = ttk.LabelFrame(body, text='Cover')
        cover.pack(side='left', fill='y')
        self.cover_label = ttk.Label(cover, width=22, anchor='center')
        self.cover_label.pack(padx=10, pady=10, ipady=60)

        buttons = ttk.Frame(self)
        buttons.pack(fill='x', padx=10, pady=10)
        ttk.Button(buttons, text='Update', command=self.update_tags).pack(side='left')

        self.list_window = TrackList(self)

    def browse(self):
        path = filedialog.askopenfilename(parent=self, title='Open', initialdir=DEFAULT_DIR,
                                          filetypes=[('MP3 files', '*.mp3')])
        if path:
            self.open_file(path)

    def open_file(self, path):
        self.func = ID3Stream(path)
        self.fillvalues()
        self.list_window.show_single(self.func)

    def fillvalues(self, track=None):
        if track is not None:
            self.func = track
        self.path_var.set(self.func.getPathname())
        for label, getter in self.FIELDS:
            self.vars[label].set(getattr(self.func, getter)())
        cover = self.func.getCover()
        if cover is None:
            self.cover_photo = None
            self.cover_label.configure(image='', text='(no cover)')
        else:
            self.cover_photo = ImageTk.PhotoImage(cover)
            self.cover_label.configure(image=self.cover_photo, text='')

    def update_tags(self):
        """Write the edited fields back to the file (the original only saved the title)"""
        if self.func is None:
            return
        self.func.setTitle(self.vars['Title'].get())
        self.func.setArtist(self.vars['Artist'].get())
        self.func.setAlbum(self.vars['Album'].get())
        self.func.setGenre(self.vars['Genre'].get())
        self.func.setTrackNumber(self.vars['Track Number'].get())
        self.fillvalues()
        self.list_window.show_single(self.func)


if __name__ == '__main__':
    app = Mp3nize()
    if len(sys.argv) > 1:
        target = sys.argv[1]
        if os.path.isdir(target):
            app.list_window.load_directory(target)
        else:
            app.open_file(target)
    app.mainloop()
