import shutil
import sys
import zipfile
from pathlib import Path
import re

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QIcon, QKeySequence, QPalette
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QToolButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


def resource_path(relative_path: str) -> str:
    base_path = getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)
    return str(Path(base_path) / relative_path)


class DropZone(QFrame):
    def __init__(self, on_files_dropped, parent=None):
        super().__init__(parent)
        self.on_files_dropped = on_files_dropped
        self.setAcceptDrops(True)
        self.setObjectName("dropZone")

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)

        title = QLabel("Dosyaları buraya sürükleyip bırak")
        title.setObjectName("dropTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel(
            ".kicad_sym -> symbols | .kicad_mod -> footprints | .step/.wrl -> 3d_models | .zip -> otomatik ayrıştırma"
        )
        subtitle.setObjectName("dropSubtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addStretch()
        self.setLayout(layout)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.setProperty("active", True)
            self.style().polish(self)
        else:
            event.ignore()

    def dragLeaveEvent(self, event):
        self.setProperty("active", False)
        self.style().polish(self)
        event.accept()

    def dropEvent(self, event):
        self.setProperty("active", False)
        self.style().polish(self)

        urls = event.mimeData().urls()
        files = []
        for url in urls:
            if url.isLocalFile():
                local_path = Path(url.toLocalFile())
                if local_path.is_file():
                    files.append(local_path)

        if files:
            self.on_files_dropped(files)
            event.acceptProposedAction()
        else:
            event.ignore()


class MainWindow(QMainWindow):
    EXTENSION_MAP = {
        ".kicad_sym": "symbols",
        ".kicad_mod": "footprints",
        ".step": "3d_models",
        ".stp": "3d_models",
        ".wrl": "3d_models",
    }
    SYMBOL_LIBRARY_FILENAME = "project-name_complist.kicad_sym"
    TRANSLATIONS = {
        "tr": {
            "title": "Kicad-Cheetos",
            "header": "Kicad-Cheetos",
            "description": "Proje klasörü seç, CompLib yapısını oluştur ve dosyaları otomatik dağıt.",
            "select_project": "Proje klasörü seç",
            "select_project_dialog": "Proje ana klasörünü seç",
            "path_not_selected": "Henüz proje klasörü seçilmedi",
            "drop_title": "Dosyaları buraya sürükleyip bırak",
            "drop_subtitle": ".kicad_sym -> symbols | .kicad_mod -> footprints | .step/.wrl -> 3d_models | .zip -> otomatik ayrıştırma | Ctrl+V -> yapıştır",
            "log_placeholder": "İşlem geçmişi burada görünecek...",
            "settings_title": "Ayarlar",
            "settings_tooltip": "Ayarlar",
            "theme_label": "Tema",
            "language_label": "Dil",
            "theme_dark": "Koyu",
            "theme_light": "Beyaz",
            "lang_tr": "Türkçe",
            "lang_en": "İngilizce",
            "project_not_selected_title": "Proje seçilmedi",
            "project_not_selected_msg": "Önce proje klasörünü seçmelisin. Ardından dosya sürükleyebilir veya Ctrl+V kullanabilirsin.",
            "project_selected": "Proje klasörü seçildi",
            "complib_ready": "CompLib hazır",
            "copied": "KOPYALANDI",
            "copied_zip": "KOPYALANDI (ZIP)",
            "skipped": "ATLANDI",
            "unsupported_ext": "desteklenmeyen uzantı",
            "zip_opening": "ZIP açılıyor",
            "zip_invalid": "geçersiz zip dosyası",
            "zip_done": "ZIP tamamlandı",
            "error": "HATA",
            "done": "Tamamlandı",
            "copied_count": "Kopyalanan",
            "skipped_count": "Atlanan",
            "paste_no_files": "Panoda işlenebilir dosya bulunamadı.",
            "symbols_created": "Sembol kütüphanesi oluşturuldu",
            "symbols_merged": "Semboller birleştirildi",
            "symbols_exists": "Sembol zaten var, atlandı",
        },
        "en": {
            "title": "Kicad-Cheetos",
            "header": "Kicad-Cheetos",
            "description": "Pick project folder, create CompLib structure, and route files automatically.",
            "select_project": "Select project folder",
            "select_project_dialog": "Select project root folder",
            "path_not_selected": "Project folder not selected yet",
            "drop_title": "Drag and drop files here",
            "drop_subtitle": ".kicad_sym -> symbols | .kicad_mod -> footprints | .step/.wrl -> 3d_models | .zip -> auto extract | Ctrl+V -> paste",
            "log_placeholder": "Operation log appears here...",
            "settings_title": "Settings",
            "settings_tooltip": "Settings",
            "theme_label": "Theme",
            "language_label": "Language",
            "theme_dark": "Dark",
            "theme_light": "Light",
            "lang_tr": "Turkish",
            "lang_en": "English",
            "project_not_selected_title": "Project not selected",
            "project_not_selected_msg": "Please select a project folder first. Then use drag-drop or Ctrl+V.",
            "project_selected": "Project folder selected",
            "complib_ready": "CompLib ready",
            "copied": "COPIED",
            "copied_zip": "COPIED (ZIP)",
            "skipped": "SKIPPED",
            "unsupported_ext": "unsupported extension",
            "zip_opening": "Opening ZIP",
            "zip_invalid": "invalid zip file",
            "zip_done": "ZIP processed",
            "error": "ERROR",
            "done": "Done",
            "copied_count": "Copied",
            "skipped_count": "Skipped",
            "paste_no_files": "No supported files found in clipboard.",
            "symbols_created": "Symbol library created",
            "symbols_merged": "Symbols merged",
            "symbols_exists": "Symbol already exists, skipped",
        },
    }

    def __init__(self):
        super().__init__()
        self.language = "tr"
        self.setWindowTitle("Kicad-Cheetos")
        self.setMinimumSize(850, 600)
        self.resize(850, 600)
        self.setWindowIcon(QIcon(resource_path("logo.png")))
        self.is_dark_theme = True

        self.project_root = None
        self.complib_root = None
        self.symbols_library_path = None
        self.footprint_pretty_dir = None

        central = QWidget()
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(24, 24, 24, 24)
        outer_layout.setSpacing(16)

        top_row = QHBoxLayout()
        top_row.setSpacing(8)

        self.header = QLabel("Kicad-Cheetos")
        self.header.setObjectName("header")
        top_row.addWidget(self.header)
        top_row.addStretch()

        self.settings_button = QToolButton()
        self.settings_button.setObjectName("settingsButton")
        self.settings_button.setText("⚙")
        self.settings_button.clicked.connect(self.open_settings_dialog)
        top_row.addWidget(self.settings_button)

        self.description = QLabel("")
        self.description.setObjectName("description")
        self.description.setWordWrap(True)

        controls = QHBoxLayout()
        controls.setSpacing(10)

        self.select_button = QPushButton("")
        self.select_button.clicked.connect(self.select_project_folder)

        self.path_label = QLabel("")
        self.path_label.setObjectName("pathLabel")
        self.path_label.setWordWrap(True)

        controls.addWidget(self.select_button, 0)
        controls.addWidget(self.path_label, 1)

        self.drop_zone = DropZone(self.process_files)
        self.drop_title_label = self.drop_zone.findChild(QLabel, "dropTitle")
        self.drop_subtitle_label = self.drop_zone.findChild(QLabel, "dropSubtitle")
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        self.log_box.setObjectName("logBox")

        outer_layout.addLayout(top_row)
        outer_layout.addWidget(self.description)
        outer_layout.addLayout(controls)
        outer_layout.addWidget(self.drop_zone, 2)
        outer_layout.addWidget(self.log_box, 1)

        central.setLayout(outer_layout)
        self.setCentralWidget(central)
        self.apply_texts()

    def log(self, text):
        self.log_box.append(text)

    def tr(self, key):
        return self.TRANSLATIONS[self.language][key]

    def apply_texts(self):
        self.setWindowTitle(self.tr("title"))
        self.header.setText(self.tr("header"))
        self.description.setText(self.tr("description"))
        self.select_button.setText(self.tr("select_project"))
        self.path_label.setText(str(self.project_root) if self.project_root else self.tr("path_not_selected"))
        self.drop_title_label.setText(self.tr("drop_title"))
        self.drop_subtitle_label.setText(self.tr("drop_subtitle"))
        self.log_box.setPlaceholderText(self.tr("log_placeholder"))
        self.settings_button.setToolTip(self.tr("settings_tooltip"))

    def keyPressEvent(self, event):
        if event.matches(QKeySequence.StandardKey.Paste):
            self.paste_from_clipboard()
            return
        super().keyPressEvent(event)

    def paste_from_clipboard(self):
        if not self.complib_root:
            QMessageBox.warning(self, self.tr("project_not_selected_title"), self.tr("project_not_selected_msg"))
            return

        mime = QApplication.clipboard().mimeData()
        files = []
        if mime.hasUrls():
            for url in mime.urls():
                if url.isLocalFile():
                    path = Path(url.toLocalFile())
                    if path.is_file():
                        files.append(path)
        elif mime.hasText():
            for raw_line in mime.text().splitlines():
                candidate = Path(raw_line.strip().strip('"'))
                if candidate.exists() and candidate.is_file():
                    files.append(candidate)

        if files:
            self.process_files(files)
        else:
            self.log(self.tr("paste_no_files"))

    def select_project_folder(self):
        selected = QFileDialog.getExistingDirectory(self, self.tr("select_project_dialog"))
        if not selected:
            return

        self.project_root = Path(selected)
        self.complib_root = self.project_root / "CompLib"
        self.symbols_library_path = (
            self.complib_root / "symbols" / self.SYMBOL_LIBRARY_FILENAME
        )
        self.footprint_pretty_dir = (
            self.complib_root / "footprints" / f"{self.project_root.name}_custom.pretty"
        )
        self.ensure_structure()

        self.apply_texts()
        self.log(f"{self.tr('project_selected')}: {self.project_root}")
        self.log(f"{self.tr('complib_ready')}: {self.complib_root}")

    def ensure_structure(self):
        if not self.complib_root:
            return

        for sub in ["symbols", "footprints", "3d_models"]:
            (self.complib_root / sub).mkdir(parents=True, exist_ok=True)

        if self.footprint_pretty_dir:
            self.footprint_pretty_dir.mkdir(parents=True, exist_ok=True)

    def target_dir_for_extension(self, ext: str, target_subfolder: str) -> Path:
        if ext == ".kicad_mod" and self.footprint_pretty_dir:
            return self.footprint_pretty_dir
        return self.complib_root / target_subfolder

    def log_target_label(self, ext: str, target_subfolder: str) -> str:
        if ext == ".kicad_mod" and self.footprint_pretty_dir:
            return f"footprints/{self.footprint_pretty_dir.name}"
        return target_subfolder

    def process_files(self, files):
        if not self.complib_root:
            QMessageBox.warning(
                self,
                self.tr("project_not_selected_title"),
                self.tr("project_not_selected_msg"),
            )
            return

        moved_count = 0
        skipped_count = 0

        for file_path in files:
            if file_path.suffix.lower() == ".zip":
                zip_moved, zip_skipped = self.process_zip_file(file_path)
                moved_count += zip_moved
                skipped_count += zip_skipped
                continue

            copied = self.copy_supported_file(file_path)
            if copied:
                moved_count += 1
            else:
                skipped_count += 1

        self.log(
            f"{self.tr('done')}. {self.tr('copied_count')}: {moved_count} | {self.tr('skipped_count')}: {skipped_count}"
        )

    def copy_supported_file(self, source_path: Path) -> bool:
        ext = source_path.suffix.lower()
        target_subfolder = self.EXTENSION_MAP.get(ext)

        if not target_subfolder:
            self.log(f"{self.tr('skipped')}: {source_path.name} ({self.tr('unsupported_ext')}: {ext})")
            return False

        if ext == ".kicad_sym":
            return self.merge_symbol_library_from_file(source_path)

        target_dir = self.target_dir_for_extension(ext, target_subfolder)
        target_file = target_dir / source_path.name

        shutil.copy2(source_path, target_file)
        self.log(
            f"{self.tr('copied')}: {source_path.name} -> {self.log_target_label(ext, target_subfolder)}"
        )
        return True

    def merge_symbol_library_from_file(self, source_path: Path) -> bool:
        try:
            content = source_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            content = source_path.read_text(encoding="utf-8", errors="ignore")
        except Exception as exc:
            self.log(f"{self.tr('error')}: {source_path.name} ({exc})")
            return False

        merged_count, duplicate_count, created = self.merge_symbol_library_content(content)

        if created:
            self.log(f"{self.tr('symbols_created')}: {self.SYMBOL_LIBRARY_FILENAME}")
        if merged_count:
            self.log(f"{self.tr('symbols_merged')}: {source_path.name} (+{merged_count})")
        if duplicate_count:
            self.log(f"{self.tr('symbols_exists')}: {source_path.name} ({duplicate_count})")
        return merged_count > 0 or created

    def merge_symbol_library_content(self, incoming_text: str):
        incoming_blocks = self.extract_symbol_blocks(incoming_text)
        if not incoming_blocks:
            return 0, 0, False

        if not self.symbols_library_path.exists():
            base_text = incoming_text.strip() + "\n"
            self.symbols_library_path.write_text(base_text, encoding="utf-8")
            return len(incoming_blocks), 0, True

        base_text = self.symbols_library_path.read_text(encoding="utf-8")
        existing_names = {name for name, _ in self.extract_symbol_blocks(base_text)}

        new_blocks = []
        duplicate_count = 0
        for name, block in incoming_blocks:
            if name and name in existing_names:
                duplicate_count += 1
                continue
            if name:
                existing_names.add(name)
            new_blocks.append(block.rstrip())

        if not new_blocks:
            return 0, duplicate_count, False

        insertion_index = base_text.rstrip().rfind(")")
        if insertion_index == -1:
            return 0, duplicate_count, False

        insertion_payload = "\n" + "\n".join(new_blocks) + "\n"
        updated_text = (
            base_text[:insertion_index] + insertion_payload + base_text[insertion_index:]
        )
        self.symbols_library_path.write_text(updated_text, encoding="utf-8")
        return len(new_blocks), duplicate_count, False

    def extract_symbol_blocks(self, library_text: str):
        blocks = []
        i = 0
        text_len = len(library_text)
        marker = "(symbol "

        while i < text_len:
            start = library_text.find(marker, i)
            if start == -1:
                break

            depth = 0
            end = start
            while end < text_len:
                char = library_text[end]
                if char == "(":
                    depth += 1
                elif char == ")":
                    depth -= 1
                    if depth == 0:
                        end += 1
                        break
                end += 1

            block = library_text[start:end]
            match = re.search(r'\(symbol\s+"([^"]+)"', block)
            symbol_name = match.group(1) if match else ""
            blocks.append((symbol_name, block))
            i = end

        return blocks

    def process_zip_file(self, zip_path: Path):
        moved_count = 0
        skipped_count = 0
        self.log(f"{self.tr('zip_opening')}: {zip_path.name}")

        try:
            with zipfile.ZipFile(zip_path, "r") as archive:
                for member in archive.infolist():
                    if member.is_dir():
                        continue

                    member_name = Path(member.filename).name
                    member_ext = Path(member_name).suffix.lower()
                    target_subfolder = self.EXTENSION_MAP.get(member_ext)

                    if not target_subfolder:
                        skipped_count += 1
                        continue

                    if member_ext == ".kicad_sym":
                        try:
                            content = archive.read(member).decode("utf-8")
                        except UnicodeDecodeError:
                            content = archive.read(member).decode("utf-8", errors="ignore")
                        merged_count, duplicate_count, created = self.merge_symbol_library_content(content)
                        if created:
                            self.log(f"{self.tr('symbols_created')}: {self.SYMBOL_LIBRARY_FILENAME}")
                        if merged_count:
                            self.log(f"{self.tr('copied_zip')}: {member_name} -> symbols (+{merged_count})")
                            moved_count += 1
                        else:
                            skipped_count += 1
                        if duplicate_count:
                            self.log(f"{self.tr('symbols_exists')}: {member_name} ({duplicate_count})")
                        continue

                    target_dir = self.target_dir_for_extension(member_ext, target_subfolder)
                    target_file = target_dir / member_name

                    with archive.open(member) as src, open(target_file, "wb") as dst:
                        shutil.copyfileobj(src, dst)

                    moved_count += 1
                    self.log(
                        f"{self.tr('copied_zip')}: {member_name} -> {self.log_target_label(member_ext, target_subfolder)}"
                    )
        except zipfile.BadZipFile:
            self.log(f"{self.tr('skipped')}: {zip_path.name} ({self.tr('zip_invalid')})")
            return 0, 1
        except Exception as exc:
            self.log(f"{self.tr('error')}: {zip_path.name} ({exc})")
            return 0, 1

        self.log(
            f"{self.tr('zip_done')}: {zip_path.name} | {self.tr('copied_count')}: {moved_count} | {self.tr('skipped_count')}: {skipped_count}"
        )
        return moved_count, skipped_count

    def open_settings_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle(self.tr("settings_title"))
        dialog.setModal(True)
        dialog.setMinimumWidth(320)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(12)

        theme_label = QLabel(self.tr("theme_label"))
        theme_combo = QComboBox()
        theme_combo.addItem(self.tr("theme_dark"), "dark")
        theme_combo.addItem(self.tr("theme_light"), "light")
        theme_combo.setCurrentIndex(0 if self.is_dark_theme else 1)

        lang_label = QLabel(self.tr("language_label"))
        lang_combo = QComboBox()
        lang_combo.addItem(self.tr("lang_tr"), "tr")
        lang_combo.addItem(self.tr("lang_en"), "en")
        lang_combo.setCurrentIndex(0 if self.language == "tr" else 1)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)

        layout.addWidget(theme_label)
        layout.addWidget(theme_combo)
        layout.addWidget(lang_label)
        layout.addWidget(lang_combo)
        layout.addWidget(buttons)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            selected_theme = theme_combo.currentData()
            selected_lang = lang_combo.currentData()
            self.is_dark_theme = selected_theme == "dark"
            self.language = selected_lang
            apply_theme(QApplication.instance(), dark=self.is_dark_theme)
            self.apply_texts()

def apply_theme(app, dark=True):
    app.setStyle("Fusion")
    palette = QPalette()
    if dark:
        palette.setColor(QPalette.ColorRole.Window, QColor(20, 23, 31))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(232, 235, 241))
        palette.setColor(QPalette.ColorRole.Base, QColor(26, 30, 40))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(31, 35, 48))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(232, 235, 241))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor(232, 235, 241))
        palette.setColor(QPalette.ColorRole.Text, QColor(232, 235, 241))
        palette.setColor(QPalette.ColorRole.Button, QColor(34, 38, 54))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(232, 235, 241))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 94, 98))
        palette.setColor(QPalette.ColorRole.Highlight, QColor(80, 121, 255))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
    else:
        palette.setColor(QPalette.ColorRole.Window, QColor(244, 246, 252))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(26, 30, 42))
        palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(240, 243, 251))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(26, 30, 42))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor(26, 30, 42))
        palette.setColor(QPalette.ColorRole.Text, QColor(26, 30, 42))
        palette.setColor(QPalette.ColorRole.Button, QColor(229, 233, 245))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(22, 27, 38))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(210, 40, 40))
        palette.setColor(QPalette.ColorRole.Highlight, QColor(66, 110, 242))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
    app.setPalette(palette)

    if dark:
        stylesheet = """
        QWidget { font-family: "Segoe UI"; font-size: 10pt; }
        QLabel#header { font-size: 18pt; font-weight: 700; color: #f0f3ff; }
        QLabel#description { color: #b7bfd8; }
        QLabel#pathLabel { background: #1d2130; border: 1px solid #343a52; border-radius: 8px; padding: 8px; color: #d7ddf2; }
        QPushButton { background: #5079ff; border: none; border-radius: 8px; color: white; padding: 8px 12px; font-weight: 600; }
        QPushButton:hover { background: #6488ff; }
        QPushButton:pressed { background: #456be0; }
        QToolButton#settingsButton { background: #2a3042; border: 1px solid #3b445f; border-radius: 15px; color: #e8ecff; min-width: 30px; min-height: 30px; font-size: 13pt; }
        QToolButton#settingsButton:hover { background: #343d55; }
        QFrame#dropZone { border: 2px dashed #596180; border-radius: 12px; background: #191d2a; }
        QFrame#dropZone[active="true"] { border: 2px dashed #7ba0ff; background: #202639; }
        QLabel#dropTitle { font-size: 14pt; font-weight: 650; color: #e8ecff; }
        QLabel#dropSubtitle { color: #98a4c9; }
        QTextEdit#logBox { border: 1px solid #343a52; border-radius: 8px; background: #1a1f2d; color: #dbe2ff; padding: 6px; }
        """
    else:
        stylesheet = """
        QWidget { font-family: "Segoe UI"; font-size: 10pt; }
        QLabel#header { font-size: 18pt; font-weight: 700; color: #1d2538; }
        QLabel#description { color: #4a5673; }
        QLabel#pathLabel { background: #ffffff; border: 1px solid #c7d0e3; border-radius: 8px; padding: 8px; color: #25314a; }
        QPushButton { background: #426ef2; border: none; border-radius: 8px; color: white; padding: 8px 12px; font-weight: 600; }
        QPushButton:hover { background: #527cf7; }
        QPushButton:pressed { background: #365fd8; }
        QToolButton#settingsButton { background: #ffffff; border: 1px solid #c7d0e3; border-radius: 15px; color: #25314a; min-width: 30px; min-height: 30px; font-size: 13pt; }
        QToolButton#settingsButton:hover { background: #eef3fe; }
        QFrame#dropZone { border: 2px dashed #93a3c5; border-radius: 12px; background: #f3f6fc; }
        QFrame#dropZone[active="true"] { border: 2px dashed #426ef2; background: #e9f0ff; }
        QLabel#dropTitle { font-size: 14pt; font-weight: 650; color: #25314a; }
        QLabel#dropSubtitle { color: #5a698b; }
        QTextEdit#logBox { border: 1px solid #c7d0e3; border-radius: 8px; background: #ffffff; color: #25314a; padding: 6px; }
        """
    app.setStyleSheet(stylesheet)


def main():
    QApplication.setAttribute(Qt.ApplicationAttribute.AA_EnableHighDpiScaling, True)
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 9))
    apply_theme(app, dark=True)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
