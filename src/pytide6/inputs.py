from collections.abc import Callable
from typing import Self

from PySide6.QtCore import QEvent, Qt
from PySide6.QtGui import QDoubleValidator, QFont, QKeyEvent, QValidator
from PySide6.QtWidgets import QLabel, QLineEdit, QStyle

from pytide6.collections import Variable
from pytide6.layout import HBoxLayout
from pytide6.panel_widget import Panel


class LineEdit(QLineEdit):
    def __init__(
        self,
        text: str = "",
        *,
        on_text_change: Callable[[str], None] = lambda _: None,
        min_width: int | None = None,
        max_width: int | None = None,
        validator: QValidator | None = None,
        tooltip: str | None = None,
        alignment: Qt.AlignmentFlag | None = None,
        on_key_enter: Callable[[str], None] | None = None,
        with_fixed_width_for_text: str | None = None,
        with_min_width_for_text: str | None = None,
        with_max_width_for_text: str | None = None,
        reactive_variable: Variable | None = None,
        suppress_keys: list[int] | None = None,
        font: QFont | None = None,
    ):
        """
        Enhancement class over `QLineEdit` in that many of common properties can be set directly in the constructor.
        Except method `LineEdit::setText(...)` (see relevant documentation for this method) this class behaves
        exactly as QLineEdit.

        :param text: text to be set as content of LineEdit.
        :param on_text_change: callback to be called when text changes.
        :param min_width: widget minimum width in pixes.
        :param max_width: widget maximum width in pixes.
        :param validator: validator for values of line edit. The line edit's `returnPressed()` and `editingFinished()`
            signals will only be emitted if `validator` validates the line edit's content as Acceptable. The user may
            change the content to any intermediate value during editing, but will be prevented from editing the text
            to a value that v validates as Invalid. This allows you to constrain the text that will be stored when
            editing is done while leaving users with enough freedom to edit the text from one valid state to another.
            To remove the current input validator, pass nullptr. The default setting is to have no input
            validator (any input is accepted up to maxLength()).
        :param tooltip: widgets tooltip.
        :param alignment: alignment of the line edit.
        :param on_key_enter: optional callback to be called keyboard key `Enter` is pressed.
        :param with_fixed_width_for_text: if provided then with width in pixels if computed for this text and a
            current font and both minimum and maximum width in pixels for LineEdit widget is set to this value.
        :param with_min_width_for_text: if provided then with width in pixels if computed for this text and a
            current font and minimum width in pixels for LineEdit widget is set to this value.
        :param with_max_width_for_text: if provided then with width in pixels if computed for this text and a
            current font and maximum width in pixels for LineEdit widget is set to this value.
        :param reactive_variable: if provided, then content of `text` in constructor is ignored. Also
            ignored `on_text_change` argument. Text of the LineEdit set to the content of `reactive_variable` and
            bidirectional callbacks are established between instance of this `LineEdit` and `reactive_variable`.
        :param suppress_keys: list of keys to suppress when `keyPressEvent(...)` is called.
        :param font: font of the LineEdit
        """
        super().__init__(text)

        self.text_changed_callbacks: list[Callable[[str], None]] = [on_text_change]

        if font is not None:
            self.setFont(font)

        if min_width is not None:
            self.setMinimumWidth(min_width)

        if max_width is not None:
            self.setMaximumWidth(max_width)

        if validator is not None:
            self.setValidator(validator)

        if tooltip is not None:
            self.setToolTip(tooltip)

        if alignment is not None:
            self.setAlignment(alignment)

        self.__on_key_enter = on_key_enter
        self.__suppress_keys = [] if suppress_keys is None else suppress_keys

        def width_for(txt: str):
            char_width = self.fontMetrics().horizontalAdvance(txt)
            frame_width = self.style().pixelMetric(QStyle.PixelMetric.PM_DefaultFrameWidth, None, self)
            return char_width + (frame_width * 4) + 6

        if with_fixed_width_for_text is not None:
            self.setFixedWidth(width_for(with_fixed_width_for_text))

        if with_min_width_for_text is not None:
            self.setMinimumWidth(width_for(with_min_width_for_text))

        if with_max_width_for_text is not None:
            self.setMaximumWidth(width_for(with_max_width_for_text))

        if reactive_variable is not None:
            self.setText(reactive_variable.str_value())
            reactive_variable.register_value_change_callback(lambda v: self.setText(reactive_variable.serializer(v)))
            self.text_changed_callbacks.append(reactive_variable.set_from_str)

        def handle_text_change(text: str):
            for callback in self.text_changed_callbacks:
                callback(text)

        self.textChanged.connect(handle_text_change)

    def setText(self, text: str | None) -> None:
        """
        Sets `text` LineEdit content. This function differs from default one present in `QLineText` in that it is
        a NO-OP if `text` is `not None` and it does not differ from content currently held in `LineText`. Otherwise,
        `text` is set to be a content of `LineEdit` and it clears the selection, clears the undo/redo history, moves
        the cursor to the end of the line, and resets the modified property to `False`. When set, `text` is truncated to
        `LineEdit::maxLength()`.
        """
        if text is None or self.text() != text:
            super().setText(text)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        if event.type() == QEvent.Type.KeyPress:
            key = event.key()
            if key in self.__suppress_keys:
                return
            elif self.__on_key_enter is not None and key in [Qt.Key.Key_Return, Qt.Key.Key_Enter]:
                self.__on_key_enter(self.text())
            else:
                super().keyPressEvent(event)
        else:
            super().keyPressEvent(event)

    def withAlignment(self, flag: Qt.AlignmentFlag) -> Self:
        self.setAlignment(flag)
        return self

    def withOnTextChange(self, f: Callable[[str], None]) -> Self:
        self.textChanged.connect(f)
        return self

    def withMinWidth(self, min_width: int) -> Self:
        self.setMinimumWidth(min_width)
        return self

    def withMaxWidth(self, max_width: int) -> Self:
        self.setMaximumWidth(max_width)
        return self

    def withValidator(self, validator: QValidator) -> Self:
        self.setValidator(validator)
        return self

    def withToolTip(self, tooltip: str) -> Self:
        self.setToolTip(tooltip)
        return self


class LineTextInput(Panel[HBoxLayout]):
    def __init__(
        self,
        label: str | None,
        text: str = "",
        *,
        on_text_change: Callable[[str], None] = lambda _: None,
        min_width: int | None = None,
        max_width: int | None = None,
        validator: QValidator | None = None,
        tooltip: str | None = None,
        alignment: Qt.AlignmentFlag | None = None,
        on_key_enter: Callable[[str], None] | None = None,
        with_fixed_width_for_text: str | None = None,
        reactive_variable: Variable[str] | None = None,
    ):
        super().__init__(HBoxLayout())

        if label is not None:
            self.addWidget(QLabel(label))

        self._input = self.addWidget(
            LineEdit(
                text,
                on_text_change=on_text_change,
                min_width=min_width,
                max_width=max_width,
                validator=validator,
                tooltip=tooltip,
                alignment=alignment,
                on_key_enter=on_key_enter,
                with_fixed_width_for_text=with_fixed_width_for_text,
                reactive_variable=reactive_variable,
            )
        )

    def text(self) -> str:
        return self._input.text()

    def setText(self, text: str) -> None:
        self._input.setText(text)


class FloatTextInput(LineTextInput):
    def __init__(
        self,
        label: str | None,
        text: str = "",
        *,
        on_text_change: Callable[[str], None] = lambda _: None,
        min_width: int | None = None,
        max_width: int | None = None,
        tooltip: str | None = None,
        alignment: Qt.AlignmentFlag | None = None,
        on_key_enter: Callable[[str], None] | None = None,
        with_fixed_width_for_text: str | None = None,
        reactive_variable: Variable[str] | None = None,
    ):
        super().__init__(
            label,
            text,
            on_text_change=on_text_change,
            min_width=min_width,
            max_width=max_width,
            validator=QDoubleValidator(),
            tooltip=tooltip,
            alignment=alignment,
            on_key_enter=on_key_enter,
            with_fixed_width_for_text=with_fixed_width_for_text,
            reactive_variable=reactive_variable,
        )
