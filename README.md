# PyTide6

Sidekick library to [PySide6](https://wiki.qt.io/Qt_for_Python). It can be used side by side with PySide6 where
appropriate. PyTide6 contains many extensions to classis PySide6 classes with intent to make this use more
intuitive and compact. For example, you could use class `VBoxLayout` instead of `QVBoxLayout`, `CheckBox` instead
of `QCheckBox` and so on.

Below you can see example of creating `AboutDialog` using just the PySide6 classes vs. PyTide6.

<table>
<thead>
<th> PySide6 </th> <th> PyTide6 </th>
</thead>
<tr>
<td style="vertical-align: top;">

```python
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout

class AboutDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent, modal=True)
        self.setWindowTitle("About")
        layout = QVBoxLayout()
        layout.addWidget(QLabel("About dialog"))
        ok_button = QPushButton("Ok")
        ok_button.clicked.connect(self.close)
        layout.addWidget(ok_button)
```

</td>
<td style="vertical-align: top;">

```python
from pytide6 import Dialog, Label, PushButton, VBoxLayout

class AboutDialog(Dialog):
    def __init__(self, parent):
        super().__init__(parent, windowTitle="About", modal=True)
        self.setLayout(VBoxLayout([
            Label("About dialog"), 
            PushButton("Ok", on_clicked=self.close)
        ]))
```

</td>
</tr>
</table>