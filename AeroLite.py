"""
LiteBrowser — a lightweight Chromium-based browser in Python
Dependencies: pip install PyQt5 PyQtWebEngine
Run:          python3 browser.py
"""

import sys
from PyQt5.QtCore import Qt, QUrl, QSize, QTimer, pyqtSignal
from PyQt5.QtGui import QIcon, QKeySequence, QFont, QPixmap
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTabWidget, QWidget, QVBoxLayout,
    QHBoxLayout, QLineEdit, QPushButton, QShortcut, QStatusBar,
    QProgressBar, QLabel, QMenu, QAction, QFrame,
    QDialog, QListWidget, QDialogButtonBox, QToolButton, QMessageBox
)
from PyQt5.QtWebEngineWidgets import (
    QWebEnginePage,
    QWebEngineView, QWebEngineSettings, QWebEngineProfile,
    QWebEngineDownloadItem
)

HOME_URL = "https://www.google.com"

# ── Colour palette ────────────────────────────────────────────────────────────
C = {
    "tab_bar_bg":     "#dee1e6",
    "tab_active":     "#ffffff",
    "tab_inactive":   "#dee1e6",
    "tab_hover":      "#c8cdd5",
    "toolbar_bg":     "#f1f3f4",
    "toolbar_border": "#dadce0",
    "btn_hover":      "#e0e3e8",
    "btn_press":      "#c8cacd",
    "text_primary":   "#202124",
    "text_secondary": "#5f6368",
    "accent":         "#1a73e8",
    "secure":         "#188038",
    "insecure":       "#d93025",
    "address_bg":     "#ffffff",
    "address_border": "#dadce0",
    "address_focus":  "#1a73e8",
}

# ── SVG icon helpers ──────────────────────────────────────────────────────────

ICONS = {
    "back":     "M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z",
    "forward":  "M12 4l-1.41 1.41L16.17 11H4v2h12.17l-5.58 5.59L12 20l8-8z",
    "reload":   "M17.65 6.35A7.958 7.958 0 0 0 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08A5.99 5.99 0 0 1 12 18c-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z",
    "stop":     "M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z",
    "home":     "M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z",
    "star":     "M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z",
    "star_out": "M22 9.24l-7.19-.62L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21 12 17.27 18.18 21l-1.63-7.03L22 9.24zM12 15.4l-3.76 2.27 1-4.28-3.32-2.88 4.38-.38L12 6.1l1.71 4.04 4.38.38-3.32 2.88 1 4.28L12 15.4z",
    "lock":     "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z",
    "unlock":   "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6h2c0-1.66 1.34-3 3-3s3 1.34 3 3v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2z",
    "info":     "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-6h2v6zm0-8h-2V7h2v2z",
    "menu":     "M12 8c1.1 0 2-.9 2-2s-.9-2-2-2-2 .9-2 2 .9 2 2 2zm0 2c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm0 6c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2z",
    "download": "M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z",
    "bookmark": "M17 3H7c-1.1 0-1.99.9-1.99 2L5 21l7-3 7 3V5c0-1.1-.9-2-2-2z",
    "history":  "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67V7z",
    "newtab":   "M19 3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-2 10h-4v4h-2v-4H7v-2h4V7h2v4h4v2z",
}


def make_icon(name, color="#5f6368", size=18):
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"'
        ' width="{s}" height="{s}"><path fill="{c}" d="{d}"/></svg>'
    ).format(s=size, c=color, d=ICONS[name])
    px = QPixmap()
    px.loadFromData(svg.encode(), "SVG")
    return QIcon(px)


def icon_btn(icon_name, tip, size=32, color=None):
    color = color or C["text_secondary"]
    btn = QPushButton()
    btn.setIcon(make_icon(icon_name, color, 18))
    btn.setIconSize(QSize(18, 18))
    btn.setToolTip(tip)
    btn.setFixedSize(size, size)
    btn.setStyleSheet((
        "QPushButton {{"
        "  background: transparent; border: none; border-radius: {r}px;"
        "}}"
        "QPushButton:hover   {{ background: {h}; }}"
        "QPushButton:pressed {{ background: {p}; }}"
        "QPushButton:disabled {{ opacity: 0.35; }}"
    ).format(r=size // 2, h=C["btn_hover"], p=C["btn_press"]))
    return btn


# ── Security badge ─────────────────────────────────────────────────────────────

class SecurityBadge(QToolButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(24, 24)
        self.setCursor(Qt.ArrowCursor)
        self.setFocusPolicy(Qt.NoFocus)
        self.setStyleSheet(
            "QToolButton { border: none; background: transparent; padding: 0; }"
        )
        self._set_unknown()

    def _set_secure(self):
        self.setIcon(make_icon("lock", C["secure"], 16))
        self.setToolTip("Connection is secure")

    def _set_insecure(self):
        self.setIcon(make_icon("unlock", C["insecure"], 16))
        self.setToolTip("Connection is not secure")

    def _set_unknown(self):
        self.setIcon(make_icon("info", C["text_secondary"], 16))
        self.setToolTip("Site information")

    def update_for_url(self, url):
        scheme = url.scheme().lower()
        if scheme == "https":
            self._set_secure()
        elif scheme == "http":
            self._set_insecure()
        else:
            self._set_unknown()


# ── Bookmark star ──────────────────────────────────────────────────────────────

class BookmarkButton(QToolButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(24, 24)
        self.setFocusPolicy(Qt.NoFocus)
        self.setCheckable(True)
        self.setStyleSheet(
            "QToolButton { border: none; background: transparent; padding: 0; }"
        )
        self._bookmarks = set()
        self._current_url = ""
        # Use toggled signal rather than clicked to avoid double-firing
        self.toggled.connect(self._on_toggled)
        self._refresh()

    def set_url(self, url):
        self._current_url = url.toString()
        self.blockSignals(True)
        self.setChecked(self._current_url in self._bookmarks)
        self.blockSignals(False)
        self._refresh()

    def _on_toggled(self, checked):
        if self._current_url:
            if checked:
                self._bookmarks.add(self._current_url)
            else:
                self._bookmarks.discard(self._current_url)
        self._refresh()

    def _refresh(self):
        if self.isChecked():
            self.setIcon(make_icon("star", "#fbbc04", 16))
            self.setToolTip("Bookmarked — click to remove")
        else:
            self.setIcon(make_icon("star_out", C["text_secondary"], 16))
            self.setToolTip("Bookmark this tab (Ctrl+D)")


# ── Address bar ────────────────────────────────────────────────────────────────

class AddressBar(QWidget):
    returnPressed = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(36)

        outer = QHBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self._frame = QFrame()
        self._frame.setObjectName("addrFrame")
        self._frame.setStyleSheet(
            "QFrame#addrFrame {"
            "  background: " + C["address_bg"] + ";"
            "  border: 1.5px solid " + C["address_border"] + ";"
            "  border-radius: 18px;"
            "}"
        )

        inner = QHBoxLayout(self._frame)
        inner.setContentsMargins(8, 0, 8, 0)
        inner.setSpacing(4)

        self.security = SecurityBadge()

        self.edit = QLineEdit()
        self.edit.setPlaceholderText("Search Google or type a URL")
        self.edit.setStyleSheet(
            "QLineEdit {"
            "  border: none; background: transparent;"
            "  font-size: 14px; color: #202124;"
            "  selection-background-color: #cde8ff;"
            "  padding: 0;"
            "}"
        )
        self.edit.returnPressed.connect(self.returnPressed)
        # Select all on focus
        self.edit.focusInEvent = self._edit_focus_in

        self.bookmark_btn = BookmarkButton()

        inner.addWidget(self.security)
        inner.addWidget(self.edit, 1)
        inner.addWidget(self.bookmark_btn)

        outer.addWidget(self._frame)

    def _edit_focus_in(self, event):
        QLineEdit.focusInEvent(self.edit, event)
        QTimer.singleShot(0, self.edit.selectAll)

    def text(self):
        return self.edit.text()

    def setText(self, t):
        self.edit.setText(t)

    def setFocus(self):
        self.edit.setFocus()
        QTimer.singleShot(0, self.edit.selectAll)

    def update_for_url(self, url):
        self.security.update_for_url(url)
        self.bookmark_btn.set_url(url)


# ── Download bar ───────────────────────────────────────────────────────────────

class DownloadBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(40)
        self.setStyleSheet("background: #323639; border-top: 1px solid #555;")

        h = QHBoxLayout(self)
        h.setContentsMargins(12, 0, 12, 0)
        h.setSpacing(8)

        lbl_icon = QLabel("⬇")
        lbl_icon.setStyleSheet("color: #8ab4f8; font-size: 16px;")

        self._name = QLabel("Downloading…")
        self._name.setStyleSheet("color: #e8eaed; font-size: 13px;")

        self._bar = QProgressBar()
        self._bar.setMaximumWidth(200)
        self._bar.setMaximumHeight(6)
        self._bar.setTextVisible(False)
        self._bar.setStyleSheet(
            "QProgressBar { background: #555; border-radius: 3px; border: none; }"
            "QProgressBar::chunk { background: #8ab4f8; border-radius: 3px; }"
        )

        close_btn = QPushButton("✕")
        close_btn.setFixedSize(24, 24)
        close_btn.setStyleSheet(
            "QPushButton { background: transparent; color: #9aa0a6;"
            "              border: none; font-size: 14px; }"
            "QPushButton:hover { color: #e8eaed; }"
        )
        close_btn.clicked.connect(self.hide)

        h.addWidget(lbl_icon)
        h.addWidget(self._name)
        h.addWidget(self._bar, 1)
        h.addWidget(close_btn)
        self.hide()

    def start_download(self, item):
        self._name.setText(item.downloadFileName() or "Downloading…")
        self._bar.setValue(0)
        self.show()
        item.downloadProgress.connect(self._on_progress)
        item.stateChanged.connect(lambda s, i=item: self._on_state(s, i))

    def _on_progress(self, received, total):
        if total > 0:
            self._bar.setValue(int(received / total * 100))

    def _on_state(self, state, item):
        if state == QWebEngineDownloadItem.DownloadCompleted:
            self._name.setText("✓  " + (item.downloadFileName() or "file"))
            QTimer.singleShot(4000, self.hide)
        elif state == QWebEngineDownloadItem.DownloadInterrupted:
            self._name.setText("Download failed")
            QTimer.singleShot(3000, self.hide)


# ── Shared web profile (YouTube-compatible) ────────────────────────────────────

def _make_profile():
    """
    Return a QWebEngineProfile configured to work with YouTube and other
    modern sites: correct user-agent, persistent storage, and all required
    features enabled.
    """
    profile = QWebEngineProfile("LiteBrowser", QApplication.instance())

    # Mimic a real Chrome user-agent so YouTube serves the full site
    profile.setHttpUserAgent(
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )

    # Accept all cookies (needed for YouTube login / watch history)
    profile.setPersistentCookiesPolicy(QWebEngineProfile.AllowPersistentCookies)

    # Enable all features on the profile's default settings
    s = profile.settings()
    s.setAttribute(QWebEngineSettings.JavascriptEnabled, True)
    s.setAttribute(QWebEngineSettings.PluginsEnabled, True)
    s.setAttribute(QWebEngineSettings.FullScreenSupportEnabled, True)
    s.setAttribute(QWebEngineSettings.ScrollAnimatorEnabled, True)
    s.setAttribute(QWebEngineSettings.JavascriptCanOpenWindows, True)
    s.setAttribute(QWebEngineSettings.JavascriptCanAccessClipboard, True)
    s.setAttribute(QWebEngineSettings.LocalStorageEnabled, True)
    # WebGL kept ON — YouTube needs it; GPU is disabled at the process level
    # so Chromium falls back to SwiftShader (software WebGL) automatically.
    s.setAttribute(QWebEngineSettings.WebGLEnabled, True)
    s.setAttribute(QWebEngineSettings.Accelerated2dCanvasEnabled, True)
    s.setAttribute(QWebEngineSettings.AutoLoadImages, True)
    s.setAttribute(QWebEngineSettings.AllowRunningInsecureContent, False)
    # Show scrollbars properly inside the web view
    s.setAttribute(QWebEngineSettings.ShowScrollBars, True)

    return profile

_PROFILE = None  # created once, after QApplication exists


def get_profile():
    global _PROFILE
    if _PROFILE is None:
        _PROFILE = _make_profile()
    return _PROFILE


# ── Browser tab ────────────────────────────────────────────────────────────────

class BrowserTab(QWebEngineView):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Use our shared profile so every tab shares cookies/storage
        page = QWebEnginePage(get_profile(), self)
        self.setPage(page)


    def createWindow(self, win_type):
        # Safe: window() might not be MainWindow if called during teardown
        win = self.window()
        if isinstance(win, MainWindow):
            return win.add_tab()
        return None

    def resizeEvent(self, event):
        """Force a repaint on resize — prevents YouTube player freeze."""
        super().resizeEvent(event)
        self.update()


# ── Simple list dialog (bookmarks / history) ───────────────────────────────────

class ListDialog(QDialog):
    def __init__(self, title, items, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(520, 420)
        self.chosen = ""
        self.setStyleSheet(
            "QDialog { background: #fff; }"
            "QListWidget { border: 1px solid #dadce0; border-radius: 6px; font-size: 13px; }"
            "QListWidget::item { padding: 8px; }"
            "QListWidget::item:selected { background: #e8f0fe; color: #1a73e8; }"
        )
        layout = QVBoxLayout(self)
        count_text = (
            "{} item{}".format(len(items), "s" if len(items) != 1 else "")
            if items else "No items yet."
        )
        count_lbl = QLabel(count_text)
        count_lbl.setStyleSheet("color: #5f6368; font-size: 12px; padding: 4px 0;")
        self.lw = QListWidget()
        for item in items:
            self.lw.addItem(item)
        self.lw.itemDoubleClicked.connect(self._accept_item)
        btns = QDialogButtonBox(QDialogButtonBox.Open | QDialogButtonBox.Cancel)
        btns.accepted.connect(self._accept_selected)
        btns.rejected.connect(self.reject)
        layout.addWidget(count_lbl)
        layout.addWidget(self.lw)
        layout.addWidget(btns)

    def _accept_selected(self):
        sel = self.lw.selectedItems()
        if sel:
            self.chosen = sel[0].text()
            self.accept()

    def _accept_item(self, item):
        self.chosen = item.text()
        self.accept()


# ── Main window ────────────────────────────────────────────────────────────────

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("LiteBrowser")
        self.resize(1280, 800)
        self._history = []          # list of {"url": ..., "title": ...}
        self._reload_connected = False
        self._build_ui()
        self._build_shortcuts()
        self.add_tab(QUrl(HOME_URL))

    # ── UI ─────────────────────────────────────────────────────────────────────

    def _build_ui(self):
        container = QWidget()
        self.setCentralWidget(container)
        root = QVBoxLayout(container)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self._build_toolbar())

        self.tabs = self._build_tab_widget()
        root.addWidget(self.tabs)

        self.download_bar = DownloadBar()
        root.addWidget(self.download_bar)

        # Status bar
        status = QStatusBar()
        status.setMaximumHeight(22)
        status.setStyleSheet(
            "background: {}; color: {}; font-size: 12px;".format(
                C["toolbar_bg"], C["text_secondary"])
        )
        self.setStatusBar(status)
        self.status_label = QLabel()
        self.status_label.setStyleSheet(
            "font-size: 12px; color: {}; padding: 0 6px;".format(C["text_secondary"])
        )
        self.load_progress = QProgressBar()
        self.load_progress.setMaximumWidth(120)
        self.load_progress.setMaximumHeight(10)
        self.load_progress.setTextVisible(False)
        self.load_progress.setStyleSheet(
            "QProgressBar { background: #dadce0; border-radius: 5px; border: none; }"
            "QProgressBar::chunk { background: " + C["accent"] + "; border-radius: 5px; }"
        )
        self.load_progress.setVisible(False)
        status.addPermanentWidget(self.status_label, 1)
        status.addPermanentWidget(self.load_progress)

        QWebEngineProfile.defaultProfile().downloadRequested.connect(
            self._on_download
        )

    def _build_toolbar(self):
        bar = QWidget()
        bar.setFixedHeight(48)
        bar.setStyleSheet(
            "background: {}; border-bottom: 1px solid {};".format(
                C["toolbar_bg"], C["toolbar_border"])
        )
        h = QHBoxLayout(bar)
        h.setContentsMargins(8, 4, 8, 4)
        h.setSpacing(2)

        self.btn_back    = icon_btn("back",    "Back  (Alt+Left)")
        self.btn_forward = icon_btn("forward", "Forward  (Alt+Right)")
        self.btn_reload  = icon_btn("reload",  "Reload  (Ctrl+R)")
        self.btn_home    = icon_btn("home",    "Home")

        div = QFrame()
        div.setFrameShape(QFrame.VLine)
        div.setFixedWidth(1)
        div.setFixedHeight(24)
        div.setStyleSheet("color: {};".format(C["toolbar_border"]))

        self.address_bar = AddressBar()

        self.btn_history  = icon_btn("history",  "History  (Ctrl+H)")
        self.btn_bookmark = icon_btn("bookmark", "Bookmarks  (Ctrl+B)")
        self.btn_download = icon_btn("download", "Downloads")
        self.btn_menu     = icon_btn("menu",     "Settings & more")

        self.btn_back.clicked.connect(self.go_back)
        self.btn_forward.clicked.connect(self.go_forward)
        # btn_reload connection is managed dynamically in load handlers
        self.btn_reload.clicked.connect(self.reload_tab)
        self._reload_connected = True
        self.btn_home.clicked.connect(self.go_home)
        self.address_bar.returnPressed.connect(self._navigate_from_bar)
        self.btn_history.clicked.connect(self._show_history)
        self.btn_bookmark.clicked.connect(self._show_bookmarks)
        self.btn_download.clicked.connect(self._toggle_download_bar)
        self.btn_menu.clicked.connect(self._show_menu)

        for w in [self.btn_back, self.btn_forward, self.btn_reload, self.btn_home,
                  div, self.address_bar,
                  self.btn_history, self.btn_bookmark, self.btn_download, self.btn_menu]:
            h.addWidget(w)

        return bar

    def _build_tab_widget(self):
        tw = QTabWidget()
        tw.setDocumentMode(True)
        tw.setTabsClosable(True)
        tw.setMovable(True)
        tw.tabCloseRequested.connect(self.close_tab)
        tw.currentChanged.connect(self._on_tab_changed)
        tw.setStyleSheet(
            "QTabWidget::pane { border: none; }"
            "QTabBar { background: " + C["tab_bar_bg"] + "; }"
            "QTabBar::tab {"
            "  background: " + C["tab_inactive"] + ";"
            "  color: " + C["text_secondary"] + ";"
            "  padding: 7px 14px 7px 10px;"
            "  border: none;"
            "  border-top-left-radius: 8px;"
            "  border-top-right-radius: 8px;"
            "  min-width: 80px; max-width: 200px;"
            "  font-size: 12px;"
            "  margin-right: 1px; margin-top: 4px;"
            "}"
            "QTabBar::tab:selected {"
            "  background: " + C["tab_active"] + ";"
            "  color: " + C["text_primary"] + ";"
            "  margin-top: 0px; font-weight: 500;"
            "}"
            "QTabBar::tab:hover:!selected {"
            "  background: " + C["tab_hover"] + ";"
            "}"
        )

        new_btn = QPushButton()
        new_btn.setIcon(make_icon("newtab", C["text_secondary"], 16))
        new_btn.setIconSize(QSize(16, 16))
        new_btn.setFixedSize(28, 28)
        new_btn.setToolTip("New Tab  (Ctrl+T)")
        new_btn.setStyleSheet(
            "QPushButton { background: transparent; border: none; border-radius: 14px; }"
            "QPushButton:hover   { background: " + C["btn_hover"] + "; }"
            "QPushButton:pressed { background: " + C["btn_press"] + "; }"
        )
        new_btn.clicked.connect(lambda: self.add_tab())
        tw.setCornerWidget(new_btn, Qt.TopRightCorner)
        return tw

    def _build_shortcuts(self):
        pairs = [
            ("Ctrl+T",         lambda: self.add_tab()),
            ("Ctrl+W",         self.close_current_tab),
            ("Ctrl+R",         self.reload_tab),
            ("F5",             self.reload_tab),
            ("Ctrl+L",         self.focus_address_bar),
            ("Alt+Left",       self.go_back),
            ("Alt+Right",      self.go_forward),
            ("Ctrl+Tab",       self._next_tab),
            ("Ctrl+Shift+Tab", self._prev_tab),
            ("Ctrl+D",         self._bookmark_current),
            ("Ctrl+H",         self._show_history),
            ("Ctrl+B",         self._show_bookmarks),
            ("Ctrl+Equal",     self._zoom_in),
            ("Ctrl+Minus",     self._zoom_out),
            ("Ctrl+0",         self._zoom_reset),
        ]
        for key, fn in pairs:
            QShortcut(QKeySequence(key), self, fn)

    # ── Tab management ─────────────────────────────────────────────────────────

    def add_tab(self, url=None):
        view = BrowserTab(self)
        if url is None:
            url = QUrl(HOME_URL)
        view.setUrl(url)

        view.titleChanged.connect(lambda t, v=view: self._update_tab_title(v, t))
        view.urlChanged.connect(lambda u, v=view: self._update_address(v, u))
        view.iconChanged.connect(lambda ic, v=view: self._update_tab_icon(v, ic))
        view.loadStarted.connect(lambda v=view: self._load_started(v))
        view.loadProgress.connect(lambda p, v=view: self._load_progress(v, p))
        view.loadFinished.connect(lambda ok, v=view: self._load_finished(v, ok))
        view.page().linkHovered.connect(self.status_label.setText)

        idx = self.tabs.addTab(view, "  New Tab")
        self.tabs.setCurrentIndex(idx)
        return view

    def close_tab(self, idx):
        if self.tabs.count() <= 1:
            self.close()
            return
        w = self.tabs.widget(idx)
        self.tabs.removeTab(idx)
        if w:
            w.deleteLater()

    def close_current_tab(self):
        self.close_tab(self.tabs.currentIndex())

    def current_view(self):
        return self.tabs.currentWidget()

    # ── Navigation ─────────────────────────────────────────────────────────────

    def go_back(self):
        v = self.current_view()
        if v:
            v.back()

    def go_forward(self):
        v = self.current_view()
        if v:
            v.forward()

    def reload_tab(self):
        v = self.current_view()
        if v:
            v.reload()

    def go_home(self):
        v = self.current_view()
        if v:
            v.setUrl(QUrl(HOME_URL))

    def focus_address_bar(self):
        self.address_bar.setFocus()

    def _next_tab(self):
        self.tabs.setCurrentIndex(
            (self.tabs.currentIndex() + 1) % self.tabs.count())

    def _prev_tab(self):
        self.tabs.setCurrentIndex(
            (self.tabs.currentIndex() - 1) % self.tabs.count())

    def _navigate_from_bar(self):
        text = self.address_bar.text().strip()
        if not text:
            return
        if "." in text.split("/")[0] and " " not in text:
            if not text.startswith(("http://", "https://")):
                text = "https://" + text
            url = QUrl(text)
        else:
            encoded = QUrl.toPercentEncoding(text).data().decode()
            url = QUrl("https://www.google.com/search?q=" + encoded)
        v = self.current_view()
        if v:
            v.setUrl(url)

    # ── Zoom ───────────────────────────────────────────────────────────────────

    def _zoom_in(self):
        v = self.current_view()
        if v:
            v.setZoomFactor(min(v.zoomFactor() + 0.1, 5.0))

    def _zoom_out(self):
        v = self.current_view()
        if v:
            v.setZoomFactor(max(v.zoomFactor() - 0.1, 0.25))

    def _zoom_reset(self):
        v = self.current_view()
        if v:
            v.setZoomFactor(1.0)

    # ── Bookmarks ──────────────────────────────────────────────────────────────

    def _bookmark_current(self):
        # Toggle star directly
        bm = self.address_bar.bookmark_btn
        bm.setChecked(not bm.isChecked())

    def _show_bookmarks(self):
        items = sorted(self.address_bar.bookmark_btn._bookmarks)
        dlg = ListDialog("Bookmarks", items, self)
        if dlg.exec_() == QDialog.Accepted and dlg.chosen:
            v = self.current_view()
            if v:
                v.setUrl(QUrl(dlg.chosen))

    # ── History ────────────────────────────────────────────────────────────────

    def _show_history(self):
        items = [h["url"] for h in reversed(self._history[-200:])]
        dlg = ListDialog("History", items, self)
        if dlg.exec_() == QDialog.Accepted and dlg.chosen:
            v = self.current_view()
            if v:
                v.setUrl(QUrl(dlg.chosen))

    def _clear_history(self):
        self._history.clear()

    # ── Downloads ──────────────────────────────────────────────────────────────

    def _toggle_download_bar(self):
        self.download_bar.setVisible(not self.download_bar.isVisible())

    def _on_download(self, item):
        item.accept()
        self.download_bar.start_download(item)

    # ── App menu ───────────────────────────────────────────────────────────────

    def _show_menu(self):
        menu = QMenu(self)
        menu.setStyleSheet(
            "QMenu {"
            "  background: #fff;"
            "  border: 1px solid " + C["toolbar_border"] + ";"
            "  border-radius: 8px; padding: 4px 0; font-size: 13px;"
            "}"
            "QMenu::item { padding: 8px 28px; color: " + C["text_primary"] + "; }"
            "QMenu::item:selected { background: #f1f3f4; }"
            "QMenu::separator { height: 1px; background: " + C["toolbar_border"] + "; margin: 4px 0; }"
        )

        def add(label, shortcut, fn):
            a = QAction(label, self)
            if shortcut:
                a.setShortcut(QKeySequence(shortcut))
            a.triggered.connect(fn)
            menu.addAction(a)

        add("New Tab",       "Ctrl+T", lambda: self.add_tab())
        add("New Window",    "",       self._new_window)
        menu.addSeparator()
        add("Zoom In",       "Ctrl+=", self._zoom_in)
        add("Zoom Out",      "Ctrl+-", self._zoom_out)
        add("Reset Zoom",    "Ctrl+0", self._zoom_reset)
        menu.addSeparator()
        add("Bookmarks",     "Ctrl+B", self._show_bookmarks)
        add("History",       "Ctrl+H", self._show_history)
        add("Clear History", "",       self._clear_history)
        menu.addSeparator()
        add("Print to PDF",  "Ctrl+P", self._print_page)
        add("About",         "",       self._show_about)

        pos = self.btn_menu.mapToGlobal(self.btn_menu.rect().bottomLeft())
        menu.exec_(pos)

    def _new_window(self):
        w = MainWindow()
        w.show()

    def _print_page(self):
        v = self.current_view()
        if v:
            v.page().printToPdf("/tmp/litebrowser_print.pdf")

    def _show_about(self):
        QMessageBox.about(
            self, "LiteBrowser",
            "<b>LiteBrowser</b><br>A lightweight Python browser<br>"
            "Built with PyQt5 + QtWebEngine (Chromium)"
        )

    # ── Signal handlers ────────────────────────────────────────────────────────

    def _update_tab_title(self, view, title):
        idx = self.tabs.indexOf(view)
        if idx >= 0:
            label = title[:22] + "…" if len(title) > 24 else title or "New Tab"
            self.tabs.setTabText(idx, "  " + label)
            if view is self.current_view():
                self.setWindowTitle(title + " — LiteBrowser")

    def _update_tab_icon(self, view, icon):
        idx = self.tabs.indexOf(view)
        if idx >= 0 and not icon.isNull():
            self.tabs.setTabIcon(idx, icon)

    def _update_address(self, view, url):
        url_str = url.toString()
        if url_str and url_str != "about:blank":
            if not self._history or self._history[-1]["url"] != url_str:
                self._history.append({"url": url_str, "title": view.title() or url_str})
        if view is self.current_view():
            self.address_bar.setText(url_str)
            self.address_bar.update_for_url(url)
            self.btn_back.setEnabled(view.history().canGoBack())
            self.btn_forward.setEnabled(view.history().canGoForward())

    def _on_tab_changed(self, idx):
        view = self.tabs.widget(idx)
        if view:
            self._update_address(view, view.url())
            self.setWindowTitle((view.title() or "New Tab") + " — LiteBrowser")

    def _load_started(self, view):
        if view is not self.current_view():
            return
        self.load_progress.setVisible(True)
        self.load_progress.setValue(0)
        self.btn_reload.setIcon(make_icon("stop", C["text_secondary"], 18))
        self.btn_reload.setToolTip("Stop loading")
        # Safely swap the reload button's action
        try:
            self.btn_reload.clicked.disconnect()
        except TypeError:
            pass
        self.btn_reload.clicked.connect(view.stop)

    def _load_progress(self, view, p):
        if view is self.current_view():
            self.load_progress.setValue(p)

    def _load_finished(self, view, ok):
        if view is not self.current_view():
            return
        self.load_progress.setVisible(False)
        self.btn_reload.setIcon(make_icon("reload", C["text_secondary"], 18))
        self.btn_reload.setToolTip("Reload  (Ctrl+R)")
        try:
            self.btn_reload.clicked.disconnect()
        except TypeError:
            pass
        self.btn_reload.clicked.connect(self.reload_tab)


# ── Entry point ────────────────────────────────────────────────────────────────

def main():
    # ── Chromium flags — must be set before QApplication ──────────────────────
    # Disable GPU/hardware acceleration: fixes glitching & freezing on YouTube
    # and other video-heavy sites inside a Qt compositor.
    import os
    os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS",
        " ".join([
            "--disable-gpu",                  # no GPU compositing
            "--disable-gpu-compositing",      # belt-and-suspenders
            "--disable-software-rasterizer",  # use Chromium's own SW path
            "--no-sandbox",                   # avoids crashes in some Linux envs
            "--disable-dev-shm-usage",        # prevents /dev/shm exhaustion
            "--autoplay-policy=no-user-gesture-required",  # allow video autoplay
        ])
    )

    # Must be set before QApplication is created
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    QApplication.setAttribute(Qt.AA_ShareOpenGLContexts, True)  # stable GL sharing

    app = QApplication(sys.argv)
    app.setApplicationName("LiteBrowser")
    app.setOrganizationName("LiteBrowser")
    app.setFont(QFont("Segoe UI", 10))
    app.setStyle("Fusion")

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
