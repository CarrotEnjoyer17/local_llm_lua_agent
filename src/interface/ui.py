from __future__ import annotations

from main import CodeGenerator
import sys
from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont
from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QTextEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSpacerItem,
    QVBoxLayout,
    QWidget,
    QMenu
)


class MessageBubble(QFrame):
    def __init__(self, text: str, is_user: bool = False) -> None:
        super().__init__()
        self.setObjectName("messageBubble")

        bubble_layout = QVBoxLayout(self)
        bubble_layout.setContentsMargins(14, 10, 14, 10)

        label = QLabel(text)
        label.setWordWrap(True)
        label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        label.setStyleSheet("color: #e6ecff;")
        bubble_layout.addWidget(label)

        if is_user:
            self.setProperty("sender", "user")
        else:
            self.setProperty("sender", "assistant")


class ChatWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.generator = CodeGenerator()
        self.setWindowTitle("Local LLM Chat")
        self.resize(1260, 780)
        self.first_message = False

        self.prompt_input = QTextEdit()
        self.prompt_input.setFixedHeight(100)
        self.model_chooser_button = QPushButton("Qwen")
        self.attach_button = QPushButton("Файл")
        self.send_button = QPushButton("Отправить")
        self.file_label = QLabel("")
        self.attached_text = ""
        self.messages_layout = None
        self.menu = QMenu()
        
        
        self.input_box = self._build_input_bar()
        self._build_buttons()
        self._build_ui()
        self._apply_styles()

    def on_click_send(self) -> None:
        text = (
            self.prompt_input.toPlainText()
            +
            (("\n" + self.attached_text) if self.attached_text else "")
        )
        self._add_message(layout=self.messages_layout, text=self.prompt_input.toPlainText(), is_user=1)
        if self.attached_text:
            self._add_message(layout=self.messages_layout, text=self.file_label.text(), is_user=1)
        pred = self.generator.get_predict(prompt=text)
        self._add_message(layout=self.messages_layout, text=pred, is_user=0)
        self.attached_text = ""
        self.prompt_input.clear()
        self.file_label.setText("")

    def on_click_attach(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите файл",
            "",
            "Code Files (*.py *.lua *.json *.txt);;All Files (*)"
        )
        if file_path:
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
            self.file_label.setText(f"{Path(file_path).name}")
            self.attached_text = text

    def _set_model(self, model_name: str):
        self.model_chooser_button.setText(model_name)
        self.generator.service.client._change_model(model_name)

    def _build_buttons(self) -> None:
        self.send_button.clicked.connect(self.on_click_send)
        self.attach_button.clicked.connect(self.on_click_attach)
        self.deepseek_choose.triggered.connect(lambda: self._set_model("Deepseek"))
        self.qwen_choose.triggered.connect(lambda: self._set_model("Qwen"))

    def _build_ui(self) -> None:
        root = QWidget()
        self.setCentralWidget(root)

        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        root_layout.addWidget(self._build_chat_area(), 1)

    def _build_chat_area(self) -> QWidget:
        wrapper = QFrame()
        wrapper.setObjectName("chatWrapper")

        layout = QVBoxLayout(wrapper)
        layout.setContentsMargins(28, 20, 28, 20)
        layout.setSpacing(14)

        header = QLabel("Lua Assistant")
        header.setObjectName("chatHeader")
        layout.addWidget(header)

        subheader = QLabel("Conversation UI template")
        subheader.setObjectName("chatSubHeader")
        layout.addWidget(subheader)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setObjectName("chatScroll")

        messages_container = QWidget()
        messages_layout = QVBoxLayout(messages_container)
        messages_layout.setContentsMargins(2, 8, 2, 8)
        messages_layout.setSpacing(10)

        self.empty_label = QLabel("No messages yet")
        self.empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_label.setObjectName("emptyLabel")

        messages_layout.addWidget(self.empty_label)

        messages_layout.addItem(
            QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        )

        scroll_area.setWidget(messages_container)
        layout.addWidget(scroll_area, 1)

        layout.addWidget(self._build_input_bar())

        self.messages_layout = messages_layout
        self.messages_container = messages_container

        return wrapper

    def _build_input_bar(self) -> QWidget:
        input_box = QFrame()
        input_box.setObjectName("inputBox")

        input_layout = QHBoxLayout(input_box)
        input_layout.setContentsMargins(12, 10, 12, 10)
        input_layout.setSpacing(10)

        self.menu.setObjectName("modelMenu")
        self.model_chooser_button.setObjectName("modelChooserButton") 
        self.deepseek_choose = self.menu.addAction("Deepseek")
        self.qwen_choose = self.menu.addAction("Qwen")
        self.model_chooser_button.setMenu(self.menu)
        input_layout.addWidget(self.model_chooser_button)

        self.prompt_input.setObjectName("promptInput")
        self.prompt_input.setPlaceholderText("Type your prompt here...")
        input_layout.addWidget(self.prompt_input, 1)

        self.attach_button.setObjectName("secondaryAction")
        input_layout.addWidget(self.attach_button)

        self.send_button.setObjectName("primaryAction")
        input_layout.addWidget(self.send_button)

        self.file_label.setObjectName("fileLabel")
        input_layout.addWidget(self.file_label)

        return input_box

    def _add_message(self, layout: QVBoxLayout, text: str, is_user: bool) -> None:
        if hasattr(self, "empty_label") and self.empty_label.isVisible():
            self.empty_label.hide()

        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)

        bubble = MessageBubble(text=text, is_user=is_user)
        bubble.setMaximumWidth(740)

        if is_user:
            row.addStretch(1)
            row.addWidget(bubble)
        else:
            row.addWidget(bubble)
            row.addStretch(1)

        layout.addLayout(row) 

    def _apply_styles(self) -> None:
        self.setStyleSheet(
            """
            QMainWindow {
                background: #1b1c20;
            }

            /* Sidebar */
            #sidebar {
                background: #0e1420;
                border-right: 1px solid #1b2333;
            }

            #sidebarTitle {
                color: #eaf0ff;
                font-size: 22px;
                font-weight: 600;
            }

            #newChatButton {
                background: #182235;
                color: #eaf0ff;
                border: 1px solid #26324a;
                border-radius: 12px;
                padding: 10px 12px;
                font-size: 13px;
            }

            #newChatButton:hover {
                background: #1d2a42;
            }

            #historyList {
                background: #0c111c;
                border: 1px solid #1b2333;
                border-radius: 12px;
                color: #cfd7ea;
                padding: 6px;
            }

            #historyList::item {
                padding: 10px;
                border-radius: 10px;
            }

            #historyList::item:hover {
                background: #151f31;
            }

            #historyList::item:selected {
                background: #22314d;
                color: #ffffff;
            }

            #sidebarFooter {
                color: #6f7f99;
                font-size: 11px;
            }

            /* Chat */
            #chatWrapper {
                background: #0b0f17;
            }

            #chatHeader {
                color: #f5f7ff;
                font-size: 28px;
                font-weight: 650;
            }

            #chatSubHeader {
                color: #8ea0bf;
                font-size: 13px;
                margin-bottom: 10px;
            }

            /* Messages */
            #messageBubble {
                border-radius: 14px;
            }

            #messageBubble[sender="assistant"] {
                background: #121a2a;
                border: 1px solid #1f2a3d;
                color: #e6ecff;
            }

            #messageBubble[sender="user"] {
                background: #1f3a5b;
                border: 1px solid #2d527f;
                color: #ffffff;
            }

            /* Input */
            #inputBox {
                background: #0f1624;
                border: 1px solid #1b2333;
                border-radius: 14px;
            }

            #promptInput {
                background: transparent;
                border: none;
                color: #eef3ff;
                font-size: 14px;
            }

            #promptInput::placeholder {
                color: #6f7f99;
            }

            #secondaryAction {
                background: #151f31;
                color: #d6def0;
                border: 1px solid #24314a;
                border-radius: 10px;
                padding: 8px 12px;
            }

            #secondaryAction:hover {
                background: #1b2740;
            }

            #primaryAction {
                background: #3b6ea8;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 8px 14px;
                font-weight: 600;
            }

            #primaryAction:hover {
                background: #4a82c2;
            }

            #fileLabel {
                color: #7f8ca7;
                font-size: 10px;
            }

            /* Empty state */
            #emptyLabel {
                color: #6f7f99;
                font-size: 14px;
                padding: 40px;
            }
            QMenu#modelMenu {
            background-color: #0f1624;
            border: 1px solid #1b2333;
            border-radius: 10px;
            padding: 6px;
            }
        
            QMenu#modelMenu::item {
                padding: 8px 25px 8px 15px;
                border-radius: 6px;
                color: #eef3ff;
                font-size: 13px;
                font-family: "Inter", sans-serif;
            }
        
            QMenu#modelMenu::item:selected {
                background-color: #1f3a5b;
                color: #ffffff;
            }
        
            QMenu#modelMenu::item:hover {
                background-color: #182235;
            }
        
            QMenu#modelMenu::separator {
                height: 1px;
                background-color: #1b2333;
                margin: 4px 8px;
            }
        
            /* Стиль для самой кнопки выбора модели */
            #modelChooserButton {
                background-color: #151f31;
                border: 1px solid #24314a;
                border-radius: 10px;
                padding: 8px 14px;
                color: #eef3ff;
                font-size: 13px;
                font-weight: 500;
            }
        
            #modelChooserButton:hover {
                background-color: #1b2740;
                border-color: #3b6ea8;
            }
        
            #modelChooserButton:pressed {
                background-color: #0f1624;
            }
            """
        )
        app_font = QFont("Inter", 10)
        app = QApplication.instance()
        if app is not None:
            app.setFont(app_font)

        palette = self.palette()
        palette.setColor(self.backgroundRole(), QColor("#11141d"))
        self.setPalette(palette)



def create_window() -> None:
    app = QApplication(sys.argv)
    window = ChatWindow()
    window.show()
    sys.exit(app.exec())
