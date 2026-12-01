import sys, re
from PySide6.QtWidgets import (QApplication,QWidget,QFileDialog,
                               QPushButton,QPlainTextEdit,QMessageBox,
                               QHBoxLayout,QVBoxLayout,QTextBrowser)


app = QApplication(sys.argv) # create app

# create & config window
window = QWidget()
window.setWindowTitle("Notepad")
window.resize(500,600)

plain = QPlainTextEdit() # text editor
browser = QTextBrowser() # view in md
path = None # set to null

plain.setStyleSheet("border: 2px solid gray; font-size: 18px;")
browser.setStyleSheet("border: 2px solid gray; font-size: 18px;")




# func: keep extra blank lines in preview
def lines(text):
    parts = re.split(r"(```.*?```)", text, flags=re.DOTALL) # separate code blocks
    for i in range(0, len(parts), 2): # only text outside code blocks
        parts[i] = re.sub(
            r"\n{2,}", # 1 or more blank lines
            lambda m: "\n\n" + "&nbsp;\n\n" * (len(m.group()) - 1),
            parts[i]
        )
    return "".join(parts)


# function to open existing file
def open_file():
    global path
    old_path = path # backup path in case of error when choosing a new one
    # file path
    new_path, _ = QFileDialog.getOpenFileName(
        window,
        "Choose text file",
        "",
        "notes (*.txt *.md)"
        )
    
    if new_path:
        try:
            with open(new_path, "r", encoding="utf-8") as archive: # open file
                file = archive.read() # read file
                plain.setPlainText(file) # write file content to editor
                browser.setMarkdown(lines(file))
        except UnicodeDecodeError:
            QMessageBox.warning(window, "Error", "File is not UTF-8")
            return # keep current file
        path = new_path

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
    browser.clear()
    path = None

in_md = False
# function to switch between editor and preview
def change_view(btn, plain, browser):
    global in_md
    if in_md:
        btn.setText("View in md")
        browser.hide()
        plain.show()
        in_md = False
    else:
        browser.setMarkdown(lines(plain.toPlainText()))
        btn.setText("View in txt")
        plain.hide()
        browser.show()
        in_md = True


# top btns
btn_new = QPushButton("New") # should clear text in plain
btn_open = QPushButton("Open") # open existing file
btn_save = QPushButton("Save") # save file
# functions
btn_new.clicked.connect(new_file)
btn_open.clicked.connect(open_file)
btn_save.clicked.connect(save_file)


# bottom btn
btn_view = QPushButton("View in md")
# function
btn_view.clicked.connect(lambda: change_view(btn_view,plain,browser))

# horiz layout for top btns
hbox1 = QHBoxLayout()
hbox1.addWidget(btn_new)
hbox1.addWidget(btn_open)
hbox1.addWidget(btn_save)

# horiz layout for bottom btn
hbox2 = QHBoxLayout()
hbox2.addWidget(btn_view)

# add layout & widgets to vert layout
vbox = QVBoxLayout(window)
vbox.addLayout(hbox1)
vbox.addWidget(plain) # the edit layout
vbox.addWidget(browser) # the view layout
vbox.addLayout(hbox2)

browser.hide() # start in edit mode

# style in btns
for btn in (btn_new, btn_open, btn_save, btn_view):
    btn.setStyleSheet("""
    QPushButton {
        border: 2px solid gray;
        border-radius: 8px;
        padding: 6px;
        font-weight: bold;
    }""")


window.show()
sys.exit(app.exec())