from PyQt6.QtWidgets import *
import sys
from PyQt6.QtCore import Qt

class TextAnalyzer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GUI_Starostina")
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Анализатор текста')
        self.setGeometry(100, 100, 600, 500)
        
       
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Основной layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        
        input_label = QLabel("Введите текст:")
        main_layout.addWidget(input_label)
        
        # Поле для ввода текста со скроллбаром
        self.text_input = QTextEdit()
        self.text_input.setAcceptRichText(False)
        main_layout.addWidget(self.text_input)
        
        # Кнопка для анализа
        analyze_button = QPushButton("Анализировать текст")
        analyze_button.clicked.connect(self.analyze_text)
        main_layout.addWidget(analyze_button)
        
        
        result_label = QLabel("Результат:")
        main_layout.addWidget(result_label)
        
        # Поле для вывода результата
        self.result_output = QTextEdit()
        self.result_output.setReadOnly(True)
        main_layout.addWidget(self.result_output)
        
        # Пространство внизу
        main_layout.addStretch(1)
        
    def analyze_text(self):
        text = self.text_input.toPlainText()
        
        if not text.strip():
            self.result_output.setPlainText("Введите текст для анализа")
            return
        
        words = text.split()
        word_count = len(words)
        char_count = len(text)
        char_no_spaces = len(text.replace(" ", ""))
        paragraph_count = len([p for p in text.split('\n') if p.strip()])
        
        has_title = any(word in text.lower() for word in ["заголовок", "title"])
        has_keywords = any(word in text.lower() for word in 
                          ["ключ", "keyword", "seo", "оптимизация", "продвижение"])
        has_links = any(link in text.lower() for link in ["http://", "https://", "www."])
        
        analysis = f"""SEO АНАЛИЗ ТЕКСТА:

ОСНОВНЫЕ МЕТРИКИ:
Количество слов: {word_count}
Количество символов: {char_count}
Количество символов без пробелов: {char_no_spaces}
Количество абзацев: {paragraph_count}

SEO-ПОКАЗАТЕЛИ:
{'Наличие заголовка/тайтла' if has_title else 'Заголовок/тайтл не найден'}
{'Ключевые слова обнаружены' if has_keywords else 'Ключевые слова не обнаружены'}
{'Ссылки присутствуют' if has_links else 'Ссылки отсутствуют'}"""
        
        self.result_output.setPlainText(analysis)


app = QApplication(sys.argv)
window = TextAnalyzer()
window.show()
sys.exit(app.exec())