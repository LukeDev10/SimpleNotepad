import sys
from PySide6.QtWidgets import (QApplication,QWidget,QFileDialog,
                               QPushButton,QPlainTextEdit,
                               QHBoxLayout,QVBoxLayout)

app = QApplication(sys.argv) # create app

# create & config window
window = QWidget()
window.setWindowTitle("Notepad")
window.resize(400,400)

plain = QPlainTextEdit() # text editor
path = None # set to null

# function to open existing file
def open_file():
    global path
    old_path = path # backup path in case of error when choosing a new one
    # file path
    path, _ = QFileDialog.getOpenFileName(
        window,
        "Choose text file",
        "",
        "notes (*.txt *.md)"
        )
    
    if path:
        with open(path, "r", encoding="utf-8") as archive: # open file
            file = archive.read() # read file
            plain.setPlainText(file) # write file content to editor
    else:
        path = old_path # restore prev value if path becomes ""


# function to save file
def save_file():
    global path
    text = plain.toPlainText() # get editor text

    # if no path, create new file & save
    if path==None:
        path, _ = QFileDialog.getSaveFileName(
            window,                    # parent window
            "Save file",               # title
            "doc.txt",                # default dir and/or name
            "Notes (*.txt *.md)"       # types
        )
        if path:
            with open(path, "w", encoding="utf-8") as archive:
                archive.write(text)

    # if path already set, just save
    elif path != "":
        with open(path, "w", encoding="utf-8") as archive:
            archive.write(text)

    # if path is "", reset to None so func runs normally
    else:
        path = None
        save_file()


# function to new blank file
def new_file():
    global path
    plain.clear()
    path = None




# top btns
btn_new = QPushButton("New") # should clear text in plain
btn_new.clicked.connect(new_file)

btn_open = QPushButton("Open") # open existing file
btn_open.clicked.connect(open_file)

btn_save = QPushButton("Save") # save file
btn_save.clicked.connect(save_file)



# close window btn
close = QPushButton("Close")
close.clicked.connect(window.close)

# horiz layout for top btns
qh = QHBoxLayout()
qh.addWidget(btn_new)
qh.addWidget(btn_open)
qh.addWidget(btn_save)

# add layout & widgets to vert layout
qv = QVBoxLayout(window)
qv.addLayout(qh)
qv.addWidget(plain)
qv.addWidget(close)

window.show()
sys.exit(app.exec())