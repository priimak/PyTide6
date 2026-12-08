![](./docs/images/waves.png)

# PyTide6

[![License - MIT](https://img.shields.io/badge/License-MIT-blue)](https://github.com/priimak/PyTide6/blob/master/LICENSE)
[![PyPI Latest Release](https://img.shields.io/pypi/v/pytide6.svg)](https://pypi.org/project/pytide6/)
[![pytest](https://github.com/priimak/PyTide6/actions/workflows/test.yml/badge.svg)](https://github.com/priimak/PyTide6/actions/workflows/test.yml)

Sidekick library to [PySide6](https://wiki.qt.io/Qt_for_Python). It can be used side by side with PySide6 where
appropriate. PyTide6 contains many (but not all) drop-in replacements for classic PySide6 classes with intent
to make their use more intuitive and compact. For example, you could use class `VBoxLayout` instead
of `QVBoxLayout`, `CheckBox` instead of `QCheckBox` and so on. New classes are added to this library while I am
working on various applications which means that I implement only functionality as needed. So when you add this library
to your project you can simply look up if PySide6 class that you are using right now has a companion class in this
library and use that instead and if does not have, then simply continue using classic PySide6 classes.

To add this library to your application do

```shell
uv add https://github.com/priimak/PyTide6.git
```

Below you can see example of creating `AboutDialog` using just the PySide6 classes vs. PyTide6.

### PySide6

```python
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QHBoxLayout, QVBoxLayout, QWidget


class AboutDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent, modal=True)
        self.setWindowTitle("About")
        layout = QVBoxLayout()
        layout.addWidget(QLabel("About dialog"), stretch=1, alignment=Qt.AlignmentFlag.AlignTop)
        ok_button = QPushButton("Ok")
        ok_button.clicked.connect(self.close)
        buttons_row_widget = QWidget()
        buttons_row_layout = QHBoxLayout()
        buttons_row_widget.setLayout(buttons_row_layout)
        buttons_row_layout.addWidget(ok_button, alignment=Qt.AlignmentFlag.AlignRight)
        layout.addWidget(buttons_row_widget)
        self.setLayout(layout)
```

### PyTide6

```python
from PySide6.QtCore import Qt
from pytide6 import Dialog, Label, PushButton, VBoxLayout, W, HBoxPanel


class AboutDialog(Dialog):
    def __init__(self, parent):
        super().__init__(parent, windowTitle="About", modal=True)
        self.setLayout(VBoxLayout([
            W(Label("About dialog"), stretch=1, alignment=Qt.AlignmentFlag.AlignTop),
            HBoxPanel([W(PushButton("Ok", on_clicked=self.close), alignment=Qt.AlignmentFlag.AlignRight)])
        ]))
```
