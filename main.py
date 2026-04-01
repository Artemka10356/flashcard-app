import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime
import random
from googletrans import Translator
import shutil


class DarkTheme:
    """Класс для темной темы"""
    COLORS = {
        'bg': '#2b2b2b',
        'fg': '#ffffff',
        'accent': '#4CAF50',
        'secondary_bg': '#3c3c3c',
        'secondary_fg': '#cccccc',
        'entry_bg': '#404040',
        'entry_fg': '#ffffff',
        'button_bg': '#404040',
        'button_fg': '#ffffff',
        'hover_bg': '#505050',
        'tree_bg': '#404040',
        'tree_fg': '#ffffff',
        'tree_selected': '#4CAF50',
        'card_bg': '#3c3c3c',
        'card_fg': '#ffffff',
        'tab_bg': '#3c3c3c',
        'tab_fg': '#ffffff',
        'tab_selected': '#4CAF50'
    }


class LightTheme:
    """Класс для светлой темы"""
    COLORS = {
        'bg': '#f0f0f0',
        'fg': '#000000',
        'accent': '#2196F3',
        'secondary_bg': '#ffffff',
        'secondary_fg': '#333333',
        'entry_bg': '#ffffff',
        'entry_fg': '#000000',
        'button_bg': '#e0e0e0',
        'button_fg': '#000000',
        'hover_bg': '#d0d0d0',
        'tree_bg': '#ffffff',
        'tree_fg': '#000000',
        'tree_selected': '#2196F3',
        'card_bg': '#ffffff',
        'card_fg': '#000000',
        'tab_bg': '#e0e0e0',
        'tab_fg': '#000000',
        'tab_selected': '#2196F3'
    }


class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flashcard App - Изучение английского")
        self.root.geometry("800x600")
    
        
        # Загрузка данных
        self.load_data()

        
        # Создание вкладок
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка редактирования
        self.edit_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.edit_frame, text="Редактирование")
        
        # Вкладка обучения
        self.study_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.study_frame, text="Обучение")
        
        # Инициализация интерфейсов
        self.setup_edit_tab()
        self.setup_study_tab()

        self.theme = DarkTheme()
        self.setup_theme()
        self.update_widget_colors()
        
        # Привязка горячих клавиш
        self.bind_hotkeys()

        self.setup_menu()

    def setup_theme(self):
        """Настройка темной темы"""
        self.root.configure(bg=self.theme.COLORS['bg'])
        
        # Стиль для ttk виджетов
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Настройка стилей
        self.style.configure('.', 
                           background=self.theme.COLORS['bg'],
                           foreground=self.theme.COLORS['fg'],
                           fieldbackground=self.theme.COLORS['entry_bg'])
        
        # Стиль для кнопок
        self.style.configure('TButton',
                           background=self.theme.COLORS['button_bg'],
                           foreground=self.theme.COLORS['button_fg'],
                           borderwidth=1,
                           focusthickness=3,
                           focuscolor=self.theme.COLORS['accent'])
        self.style.map('TButton',
                      background=[('active', self.theme.COLORS['hover_bg']),
                                 ('pressed', self.theme.COLORS['accent'])])
        
        # Стиль для вкладок
        self.style.configure('TNotebook',
                           background=self.theme.COLORS['bg'],
                           borderwidth=0)
        self.style.configure('TNotebook.Tab',
                           background=self.theme.COLORS['tab_bg'],
                           foreground=self.theme.COLORS['tab_fg'],
                           padding=[10, 5])
        self.style.map('TNotebook.Tab',
                      background=[('selected', self.theme.COLORS['tab_selected']),
                                 ('active', self.theme.COLORS['hover_bg'])])
        
        # Стиль для фреймов
        self.style.configure('TFrame',
                           background=self.theme.COLORS['bg'])
        
        # Стиль для меток
        self.style.configure('TLabel',
                           background=self.theme.COLORS['bg'],
                           foreground=self.theme.COLORS['fg'])
        
        # Стиль для полей ввода
        self.style.configure('TEntry',
                           fieldbackground=self.theme.COLORS['entry_bg'],
                           foreground=self.theme.COLORS['entry_fg'],
                           insertcolor=self.theme.COLORS['fg'])
        
        # Стиль для комбобоксов
        self.style.configure('TCombobox',
                           fieldbackground=self.theme.COLORS['entry_bg'],
                           background=self.theme.COLORS['button_bg'],
                           foreground=self.theme.COLORS['fg'])
        
        # Стиль для чекбоксов
        self.style.configure('TCheckbutton',
                           background=self.theme.COLORS['bg'],
                           foreground=self.theme.COLORS['fg'])
        
        # Стиль для Treeview
        self.style.configure('Treeview',
                           background=self.theme.COLORS['tree_bg'],
                           foreground=self.theme.COLORS['tree_fg'],
                           fieldbackground=self.theme.COLORS['tree_bg'])
        self.style.map('Treeview',
                      background=[('selected', self.theme.COLORS['tree_selected'])])
        
        # Стиль для скроллбара
        self.style.configure('Vertical.TScrollbar',
                           background=self.theme.COLORS['button_bg'],
                           troughcolor=self.theme.COLORS['bg'],
                           borderwidth=0)
        
    def setup_menu(self):
        """Создание меню для переключения темы"""
        menubar = tk.Menu(self.root, bg=self.theme.COLORS['bg'], fg=self.theme.COLORS['fg'])
        self.root.config(menu=menubar)
        
        theme_menu = tk.Menu(menubar, tearoff=0, bg=self.theme.COLORS['bg'], fg=self.theme.COLORS['fg'])
        menubar.add_cascade(label="Тема", menu=theme_menu)
        theme_menu.add_command(label="Темная", command=self.enable_dark_theme)
        theme_menu.add_command(label="Светлая", command=self.enable_light_theme)
        
    def enable_dark_theme(self):
        """Включение темной темы"""
        self.theme = DarkTheme()
        self.setup_theme()
        self.update_widget_colors()
        
    def enable_light_theme(self):
        """Включение светлой темы"""
        self.theme = LightTheme()
        self.setup_theme()
        self.update_widget_colors()
        
    def update_widget_colors(self):
        """Обновление цветов виджетов"""
        # Обновляем цвета основных виджетов
        if hasattr(self, 'card_text'):
            self.card_text.configure(bg=self.theme.COLORS['card_bg'], 
                                   fg=self.theme.COLORS['card_fg'],
                                   insertbackground=self.theme.COLORS['fg'])
        # Обновляем статус выученности
        if hasattr(self, 'known_status'):
            self.known_status.configure(background=self.theme.COLORS['card_bg'])
            
        # Обновляем фрейм карточки
        if hasattr(self, 'card_frame'):
            self.card_frame.configure(style='Card.TFrame')
        
        # Перерисовываем текущую карточку
        if hasattr(self, 'current_cards') and self.current_cards:
            self.show_current_card()
        
    def bind_hotkeys(self):
        """Привязка горячих клавиш"""
        # Стрелочки для навигации
        self.root.bind('<Left>', lambda e: self.previous_card())
        self.root.bind('<Right>', lambda e: self.next_card())
        # Пробел для переворота
        self.root.bind('<space>', self.flip_card)
        # Escape для возврата в обычное состояние
        self.root.bind('<Escape>', lambda e: self.reset_card_state())
        # Клавиша 'K' для отметки как выученное
        self.root.bind('<k>', lambda e: self.toggle_known())
        self.root.bind('<K>', lambda e: self.toggle_known())

        # Ctrl+D для темной темы, Ctrl+L для светлой
        self.root.bind('<Control-d>', lambda e: self.enable_dark_theme())
        self.root.bind('<Control-l>', lambda e: self.enable_light_theme())
        
    def reset_card_state(self):
        """Сброс состояния карточки (если перевернута)"""
        if self.is_flipped:
            self.is_flipped = False
            self.show_current_card()

    def save_categories(self):
        """Сохранение списка категорий в файл"""
        with open(self.categories_file, 'w', encoding='utf-8') as f:
            json.dump(self.categories, f, ensure_ascii=False, indent=2)
        
    def load_data(self):
        """Загрузка данных из файлов с миграцией из старого формата"""
        self.data_file = "flashcards_data.json"
        self.categories_file = "categories.json"
        
        # Сначала проверяем и мигрируем старые данные
        self.migrate_old_data()
        
        # Затем загружаем категории
        if os.path.exists(self.categories_file):
            with open(self.categories_file, 'r', encoding='utf-8') as f:
                self.categories = json.load(f)
        else:
            self.categories = ["Общие"]
            self.save_categories()
        
        # Загрузка карточек и частей категорий из новой структуры
        self.flashcards = {}
        self.category_parts = {}
        
        for category in self.categories:
            category_folder = f"categories/{category}"
            main_file = f"{category_folder}/_all.json"
            
            # Создаем папку категории если не существует
            os.makedirs(category_folder, exist_ok=True)
            
            # Загружаем основные карточки категории
            if os.path.exists(main_file):
                with open(main_file, 'r', encoding='utf-8') as f:
                    self.flashcards[category] = json.load(f)
            else:
                # Если файла нет, создаем пустой список
                self.flashcards[category] = []
                self.save_category_cards(category)
            
            # Загружаем информацию о частях категории
            parts_file = f"{category_folder}/_parts.json"
            if os.path.exists(parts_file):
                with open(parts_file, 'r', encoding='utf-8') as f:
                    self.category_parts[category] = json.load(f)
            else:
                self.category_parts[category] = {
                    "parts_enabled": False,
                    "part_size": 25,
                    "parts": []
                }
                self.save_category_parts(category)
        
        # Инициализация поля 'known' для существующих карточек, если его нет
        for category in self.flashcards:
            for card in self.flashcards[category]:
                if 'known' not in card:
                    card['known'] = False
    
    def save_flashcards(self):
        """Сохранение всех карточек (для обратной совместимости)"""
        # Эта функция теперь не используется, но оставлена для совместимости
        pass
    
    def save_category_cards(self, category):
        """Сохранение карточек конкретной категории"""
        category_folder = f"categories/{category}"
        os.makedirs(category_folder, exist_ok=True)
        
        main_file = f"{category_folder}/_all.json"
        with open(main_file, 'w', encoding='utf-8') as f:
            json.dump(self.flashcards[category], f, ensure_ascii=False, indent=2)
    
    def save_category_parts(self, category):
        """Сохранение информации о частях категории"""
        category_folder = f"categories/{category}"
        os.makedirs(category_folder, exist_ok=True)
        
        parts_file = f"{category_folder}/_parts.json"
        with open(parts_file, 'w', encoding='utf-8') as f:
            json.dump(self.category_parts[category], f, ensure_ascii=False, indent=2)

    def migrate_old_data(self):
        """Миграция данных из старого формата в новый"""
        if not os.path.exists(self.data_file):
            return  # Старого файла нет, нечего мигрировать
        
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                old_flashcards = json.load(f)
            
            print(f"Найден старый файл с данными. Категории: {list(old_flashcards.keys())}")
            
            # Сначала загружаем текущие категории (если файл categories.json уже существует)
            current_categories = []
            if os.path.exists(self.categories_file):
                with open(self.categories_file, 'r', encoding='utf-8') as f:
                    current_categories = json.load(f)
            
            # Обновляем список категорий из старых данных
            for category in old_flashcards.keys():
                if category not in current_categories:
                    current_categories.append(category)
            
            # Сохраняем обновленный список категорий
            with open(self.categories_file, 'w', encoding='utf-8') as f:
                json.dump(current_categories, f, ensure_ascii=False, indent=2)
            
            # Переносим данные для каждой категории
            for category, cards in old_flashcards.items():
                category_folder = f"categories/{category}"
                os.makedirs(category_folder, exist_ok=True)
                
                main_file = f"{category_folder}/_all.json"
                
                # Сохраняем карточки в новом формате
                with open(main_file, 'w', encoding='utf-8') as f:
                    json.dump(cards, f, ensure_ascii=False, indent=2)
                
                print(f"Перенесена категория '{category}' с {len(cards)} карточками")
                
                # Создаем файл частей
                parts_file = f"{category_folder}/_parts.json"
                if not os.path.exists(parts_file):
                    parts_data = {
                        "parts_enabled": False,
                        "part_size": 25,
                        "parts": []
                    }
                    with open(parts_file, 'w', encoding='utf-8') as f:
                        json.dump(parts_data, f, ensure_ascii=False, indent=2)
            
            # Создаем резервную копию старого файла
            backup_file = "flashcards_data.json.backup"
            if os.path.exists(self.data_file):
                os.rename(self.data_file, backup_file)
            
            print(f"Миграция завершена! Старый файл сохранен как: {backup_file}")
            messagebox.showinfo("Миграция завершена", 
                            f"Данные успешно перенесены в новую структуру!\n"
                            f"Перенесено категорий: {len(old_flashcards)}\n"
                            f"Старый файл сохранен как: {backup_file}")
            
        except Exception as e:
            print(f"Ошибка миграции: {str(e)}")
            messagebox.showerror("Ошибка миграции", f"Не удалось перенести данные: {str(e)}")
    
    def split_category_into_parts(self, category):
        """Разбивает категорию на части"""
        cards = self.flashcards[category]
        if not cards:
            messagebox.showwarning("Предупреждение", f"В категории '{category}' нет карточек!")
            return
        
        part_size = self.category_parts[category]["part_size"]
        if part_size <= 0:
            messagebox.showerror("Ошибка", "Размер части должен быть больше 0!")
            return
        
        # Создаем части
        parts = []
        for i in range(0, len(cards), part_size):
            part_cards = cards[i:i + part_size]
            part_name = f"Часть {len(parts) + 1}"
            parts.append({
                "name": part_name,
                "cards": part_cards,
                "enabled": True
            })
        
        self.category_parts[category]["parts"] = parts
        self.category_parts[category]["parts_enabled"] = True
        self.save_category_parts(category)
        
        messagebox.showinfo("Успех", 
                           f"Категория '{category}' разбита на {len(parts)} частей по {part_size} карточек!")
    
    def update_category_parts(self, category):
        """Обновляет части категории при изменении карточек"""
        if not self.category_parts[category]["parts_enabled"]:
            return
        
        cards = self.flashcards[category]
        part_size = self.category_parts[category]["part_size"]
        
        # Пересоздаем части
        new_parts = []
        card_index = 0
        
        for old_part in self.category_parts[category]["parts"]:
            part_cards = cards[card_index:card_index + part_size]
            if part_cards:  # Только если есть карточки для этой части
                new_parts.append({
                    "name": old_part["name"],
                    "cards": part_cards,
                    "enabled": old_part["enabled"]
                })
                card_index += len(part_cards)
        
        # Добавляем новые части если карточек стало больше
        while card_index < len(cards):
            part_cards = cards[card_index:card_index + part_size]
            part_name = f"Часть {len(new_parts) + 1}"
            new_parts.append({
                "name": part_name,
                "cards": part_cards,
                "enabled": True
            })
            card_index += len(part_cards)
        
        self.category_parts[category]["parts"] = new_parts
        self.save_category_parts(category)
    
    def setup_edit_tab(self):
        """Настройка вкладки редактирования"""
        # Фрейм для выбора категории
        category_frame = ttk.Frame(self.edit_frame)
        category_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(category_frame, text="Категория:").pack(side='left')
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(category_frame, textvariable=self.category_var, values=self.categories)
        self.category_combo.pack(side='left', padx=5)
        self.category_combo.set(self.categories[0])
        
        # Кнопки управления категориями
        ttk.Button(category_frame, text="+", width=3, command=self.add_category).pack(side='left', padx=2)
        ttk.Button(category_frame, text="-", width=3, command=self.delete_category).pack(side='left', padx=2)
        
        # Кнопка для управления частями категории
        ttk.Button(category_frame, text="Управление частями", command=self.manage_parts).pack(side='left', padx=10)
        
        # Фрейм для ввода данных карточки
        input_frame = ttk.Frame(self.edit_frame)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(input_frame, text="Английское слово:").grid(row=0, column=0, sticky='w', pady=2)
        self.english_entry = ttk.Entry(input_frame, width=40)
        self.english_entry.grid(row=0, column=1, padx=5, pady=2)
        
        # Кнопка для автоматического перевода
        ttk.Button(input_frame, text="Предложить перевод", 
                  command=self.suggest_translation).grid(row=0, column=2, padx=5, pady=2)
        
        ttk.Label(input_frame, text="Русский перевод:").grid(row=1, column=0, sticky='w', pady=2)
        self.russian_entry = ttk.Entry(input_frame, width=40)
        self.russian_entry.grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(input_frame, text="Пример использования:").grid(row=2, column=0, sticky='w', pady=2)
        self.example_entry = ttk.Entry(input_frame, width=40)
        self.example_entry.grid(row=2, column=1, padx=5, pady=2)
        
        # Привязка события потери фокуса для автоматического перевода
        self.english_entry.bind('<FocusOut>', self.auto_suggest_translation)
        
        # Кнопки управления
        button_frame = ttk.Frame(self.edit_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Добавить карточку", command=self.add_flashcard).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Очистить поля", command=self.clear_fields).pack(side='left', padx=5)
        
        # Список карточек
        list_frame = ttk.Frame(self.edit_frame)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        ttk.Label(list_frame, text="Карточки в категории:").pack(anchor='w')
        
        # Treeview для отображения карточек
        columns = ("english", "russian", "example", "known")
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)
        
        self.tree.heading("english", text="Английское слово")
        self.tree.heading("russian", text="Русский перевод")
        self.tree.heading("example", text="Пример")
        self.tree.heading("known", text="Выучено")
        
        self.tree.column("english", width=150)
        self.tree.column("russian", width=150)
        self.tree.column("example", width=200)
        self.tree.column("known", width=80)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Привязка событий
        self.tree.bind('<Double-1>', self.edit_selected_card)
        self.category_combo.bind('<<ComboboxSelected>>', self.update_card_list)
        
        # Кнопки для управления карточками
        card_buttons_frame = ttk.Frame(list_frame)
        card_buttons_frame.pack(pady=5)
        
        ttk.Button(card_buttons_frame, text="Удалить выбранную", command=self.delete_selected_card).pack(side='left', padx=5)
        ttk.Button(card_buttons_frame, text="Отметить как выученное", command=self.mark_selected_known).pack(side='left', padx=5)
        ttk.Button(card_buttons_frame, text="Снять отметку выученного", command=self.mark_selected_unknown).pack(side='left', padx=5)
        
        # Первоначальное обновление списка
        self.update_card_list()
    
    def manage_parts(self):
        """Управление частями категории"""
        category = self.category_var.get()
        
        parts_window = tk.Toplevel(self.root)
        parts_window.title(f"Управление частями - {category}")
        parts_window.geometry("500x400")
        parts_window.transient(self.root)
        parts_window.grab_set()
        
        # Настройка размера частей
        size_frame = ttk.Frame(parts_window)
        size_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(size_frame, text="Размер части:").pack(side='left')
        part_size_var = tk.IntVar(value=self.category_parts[category]["part_size"])
        part_size_spin = ttk.Spinbox(size_frame, from_=5, to=100, width=10, textvariable=part_size_var)
        part_size_spin.pack(side='left', padx=5)
        
        ttk.Button(size_frame, text="Разбить на части", 
                  command=lambda: self.apply_part_size(category, part_size_var.get(), parts_window)).pack(side='left', padx=10)
        
        # Информация о текущем состоянии
        info_frame = ttk.Frame(parts_window)
        info_frame.pack(fill='x', padx=10, pady=5)
        
        total_cards = len(self.flashcards[category])
        ttk.Label(info_frame, text=f"Всего карточек: {total_cards}").pack(anchor='w')
        
        if self.category_parts[category]["parts_enabled"]:
            part_size = self.category_parts[category]["part_size"]
            num_parts = len(self.category_parts[category]["parts"])
            ttk.Label(info_frame, text=f"Частей: {num_parts}, по {part_size} карточек").pack(anchor='w')
        
        # Список частей
        parts_list_frame = ttk.Frame(parts_window)
        parts_list_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        ttk.Label(parts_list_frame, text="Части категории:").pack(anchor='w')
        
        # Treeview для отображения частей
        parts_columns = ("name", "cards_count", "enabled")
        parts_tree = ttk.Treeview(parts_list_frame, columns=parts_columns, show='headings', height=8)
        
        parts_tree.heading("name", text="Название части")
        parts_tree.heading("cards_count", text="Кол-во карточек")
        parts_tree.heading("enabled", text="Активна")
        
        parts_tree.column("name", width=200)
        parts_tree.column("cards_count", width=100)
        parts_tree.column("enabled", width=80)
        
        parts_scrollbar = ttk.Scrollbar(parts_list_frame, orient='vertical', command=parts_tree.yview)
        parts_tree.configure(yscrollcommand=parts_scrollbar.set)
        
        parts_tree.pack(side='left', fill='both', expand=True)
        parts_scrollbar.pack(side='right', fill='y')
        
        # Заполняем список частей
        def update_parts_list():
            parts_tree.delete(*parts_tree.get_children())
            if self.category_parts[category]["parts_enabled"]:
                for part in self.category_parts[category]["parts"]:
                    enabled_text = "Да" if part["enabled"] else "Нет"
                    parts_tree.insert('', 'end', values=(
                        part["name"], 
                        len(part["cards"]), 
                        enabled_text
                    ))
        
        update_parts_list()
        
        # Кнопки управления частями
        parts_buttons_frame = ttk.Frame(parts_window)
        parts_buttons_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Button(parts_buttons_frame, text="Переключить активность", 
                  command=lambda: self.toggle_part_enabled(category, parts_tree, update_parts_list)).pack(side='left', padx=5)
        
        ttk.Button(parts_buttons_frame, text="Отключить части", 
                  command=lambda: self.disable_parts(category, parts_window)).pack(side='left', padx=5)
        
        ttk.Button(parts_buttons_frame, text="Закрыть", 
                  command=parts_window.destroy).pack(side='right', padx=5)
    
    def apply_part_size(self, category, part_size, window):
        """Применяет новый размер части и переразбивает категорию"""
        if part_size <= 0:
            messagebox.showerror("Ошибка", "Размер части должен быть больше 0!")
            return
        
        self.category_parts[category]["part_size"] = part_size
        self.split_category_into_parts(category)
        window.destroy()
        self.manage_parts()  # Переоткрываем окно с обновленными данными
    
    def toggle_part_enabled(self, category, parts_tree, update_callback):
        """Переключает активность выбранной части"""
        selection = parts_tree.selection()
        if not selection:
            messagebox.showwarning("Предупреждение", "Выберите часть для переключения!")
            return
        
        item = selection[0]
        values = parts_tree.item(item, 'values')
        part_name = values[0]
        
        # Находим и переключаем часть
        for part in self.category_parts[category]["parts"]:
            if part["name"] == part_name:
                part["enabled"] = not part["enabled"]
                break
        
        self.save_category_parts(category)
        update_callback()
    
    def disable_parts(self, category, window):
        """Отключает систему частей для категории"""
        self.category_parts[category]["parts_enabled"] = False
        self.category_parts[category]["parts"] = []
        self.save_category_parts(category)
        messagebox.showinfo("Успех", f"Система частей отключена для категории '{category}'")
        window.destroy()
    
    def setup_study_tab(self):
        """Настройка вкладки обучения"""
        # Выбор категории для изучения
        study_category_frame = ttk.Frame(self.study_frame)
        study_category_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(study_category_frame, text="Выберите категорию:").pack(side='left')
        self.study_category_var = tk.StringVar()
        self.study_category_combo = ttk.Combobox(study_category_frame, textvariable=self.study_category_var, 
                                                values=self.categories, state="readonly")
        self.study_category_combo.pack(side='left', padx=5)
        self.study_category_combo.set(self.categories[0])
        
        # Выбор части категории
        ttk.Label(study_category_frame, text="Часть:").pack(side='left', padx=(20, 5))
        self.study_part_var = tk.StringVar()
        self.study_part_combo = ttk.Combobox(study_category_frame, textvariable=self.study_part_var, 
                                            state="readonly", width=15)
        self.study_part_combo.pack(side='left', padx=5)
        
        # Привязка события смены категории
        self.study_category_combo.bind('<<ComboboxSelected>>', self.update_study_parts)
        
        # Настройки изучения
        settings_frame = ttk.Frame(self.study_frame)
        settings_frame.pack(fill='x', padx=10, pady=5)
        
        self.only_unknown_var = tk.BooleanVar()
        self.only_unknown_check = ttk.Checkbutton(settings_frame, text="Только невыученные", 
                                                 variable=self.only_unknown_var)
        self.only_unknown_check.pack(side='left', padx=5)
        
        self.random_order_var = tk.BooleanVar(value=True)
        self.random_order_check = ttk.Checkbutton(settings_frame, text="Случайный порядок", 
                                                variable=self.random_order_var)
        self.random_order_check.pack(side='left', padx=5)
        
        ttk.Button(study_category_frame, text="Начать изучение", command=self.start_study).pack(side='left', padx=20)
        
        # Фрейм для отображения карточки
        self.card_frame = ttk.Frame(self.study_frame, relief='raised', borderwidth=2)
        self.card_frame.pack(fill='both', expand=True, padx=20, pady=20)
        self.card_frame.bind('<Button-1>', self.flip_card)
        
        # Текстовые элементы карточки
        self.card_text = tk.Text(self.card_frame, wrap='word', font=('Arial', 14), 
                                height=10, width=40, padx=20, pady=20)
        self.card_text.pack(fill='both', expand=True, padx=10, pady=10)
        self.card_text.config(state='disabled')
        
        # Статус выученности
        self.known_status = ttk.Label(self.card_frame, text="", font=('Arial', 10))
        self.known_status.pack(pady=5)
        
        # Кнопки навигации
        nav_frame = ttk.Frame(self.study_frame)
        nav_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Button(nav_frame, text="← Предыдущая", command=self.previous_card).pack(side='left')
        ttk.Button(nav_frame, text="Перевернуть", command=self.flip_card).pack(side='left', padx=10)
        ttk.Button(nav_frame, text="Выучено (K)", command=self.toggle_known).pack(side='left', padx=10)
        ttk.Button(nav_frame, text="Следующая →", command=self.next_card).pack(side='right')
        
        # Подсказка управления
        help_label = ttk.Label(self.study_frame, 
                              text="Управление: ← → - навигация, Space - перевернуть, K - выучено, Esc - сброс", 
                              font=('Arial', 8), foreground='gray')
        help_label.pack(pady=5)
        
        # Переменные для режима обучения
        self.current_category = None
        self.current_part = None
        self.current_cards = []
        self.current_index = 0
        self.is_flipped = False
        
        # Первоначальное обновление списка частей
        self.update_study_parts()
    
    def update_study_parts(self, event=None):
        """Обновляет список частей для выбранной категории"""
        category = self.study_category_var.get()
        parts_list = ["Все карточки"]  # Всегда доступна опция "Все карточки"
        
        if (category in self.category_parts and 
            self.category_parts[category]["parts_enabled"]):
            for part in self.category_parts[category]["parts"]:
                if part["enabled"]:
                    parts_list.append(part["name"])
        
        self.study_part_combo['values'] = parts_list
        if parts_list:
            self.study_part_combo.set(parts_list[0])
    
    def suggest_translation(self):
        """Предложить перевод с помощью переводчика"""
        english_word = self.english_entry.get().strip()
        if not english_word:
            messagebox.showwarning("Предупреждение", "Введите английское слово для перевода")
            return
        
        try:
            # Создаем переводчик
            translator = Translator()
            # Переводим с английского на русский
            translation = translator.translate(english_word, src='en', dest='ru')
            
            if translation and translation.text:
                current_text = self.russian_entry.get()
                if not current_text:
                    self.russian_entry.delete(0, tk.END)
                    self.russian_entry.insert(0, translation.text)
                else:
                    # Если уже есть текст, предлагаем его заменить
                    # if messagebox.askyesno("Перевод", 
                    #                     f"Найден перевод: '{translation.text}'\nЗаменить текущий текст?"):
                    self.russian_entry.delete(0, tk.END)
                    self.russian_entry.insert(0, translation.text)
        
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось получить перевод: {str(e)}\n\n"
                                        "Проверьте подключение к интернету.")
    
    def auto_suggest_translation(self, event=None):
        """Автоматическое предложение перевода при потере фокуса"""
        english_word = self.english_entry.get().strip()
        russian_word = self.russian_entry.get().strip()
        
        # Предлагаем перевод только если английское слово введено, а русское поле пустое
        if english_word and not russian_word:
            self.suggest_translation()
    
    def is_english_word_unique(self, english_word, category, exclude_card=None):
        """Проверяет, уникально ли английское слово в категории"""
        english_word_lower = english_word.lower().strip()
        for card in self.flashcards[category]:
            # Если это редактирование существующей карточки, исключаем её из проверки
            if exclude_card and card == exclude_card:
                continue
            if card['english'].lower().strip() == english_word_lower:
                return False
        return True
    
    def add_category(self):
        """Добавление новой категории"""
        new_category = simpledialog.askstring("Новая категория", "Введите название новой категории:")
        if new_category and new_category not in self.categories:
            self.categories.append(new_category)
            self.flashcards[new_category] = []
            
            # Инициализация системы частей для новой категории
            self.category_parts[new_category] = {
                "parts_enabled": False,
                "part_size": 25,
                "parts": []
            }
            
            self.category_combo['values'] = self.categories
            self.study_category_var.set(new_category)
            self.study_category_combo['values'] = self.categories
            
            self.save_categories()
            self.save_category_cards(new_category)
            self.save_category_parts(new_category)

            
            # Создаем папку категории
            os.makedirs(f"categories/{new_category}", exist_ok=True)
            
            messagebox.showinfo("Успех", f"Категория '{new_category}' добавлена!")
    
    def delete_category(self):
        """Удаление категории"""
        category = self.category_var.get()
        if category == "Общие":
            messagebox.showerror("Ошибка", "Нельзя удалить базовую категорию 'Общие'!")
            return
        
        if messagebox.askyesno("Подтверждение", f"Удалить категорию '{category}' и все её карточки?"):
            self.categories.remove(category)
            del self.flashcards[category]
            del self.category_parts[category]
            
            self.category_combo['values'] = self.categories
            self.category_combo.set(self.categories[0] if self.categories else "")
            
            self.study_category_var.set(self.categories[0] if self.categories else "")
            self.study_category_combo['values'] = self.categories
            
            self.save_categories()
            
            # Удаляем папку категории
            category_folder = f"categories/{category}"
            if os.path.exists(category_folder):
                shutil.rmtree(category_folder)
            
            self.update_card_list()
            self.update_study_parts()
    
    def add_flashcard(self):
        """Добавление новой карточки"""
        english = self.english_entry.get().strip()
        russian = self.russian_entry.get().strip()
        example = self.example_entry.get().strip()
        category = self.category_var.get()
        
        if not english or not russian:
            messagebox.showerror("Ошибка", "Заполните английское слово и перевод!")
            return
        
        # Проверка на уникальность английского слова в категории
        if not self.is_english_word_unique(english, category):
            messagebox.showerror("Ошибка", 
                               f"Карточка с английским словом '{english}' уже существует в категории '{category}'!\n"
                               f"Используйте другое слово или отредактируйте существующую карточку.")
            return
        
        card = {
            'english': english,
            'russian': russian,
            'example': example,
            'known': False,
            'created': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.flashcards[category].append(card)
        self.save_category_cards(category)
        
        # Обновляем части если они активны
        if self.category_parts[category]["parts_enabled"]:
            self.update_category_parts(category)
        
        self.update_card_list()
        self.clear_fields()
        messagebox.showinfo("Успех", "Карточка добавлена!")
    
    def clear_fields(self):
        """Очистка полей ввода"""
        self.english_entry.delete(0, tk.END)
        self.russian_entry.delete(0, tk.END)
        self.example_entry.delete(0, tk.END)
    
    def update_card_list(self, event=None):
        """Обновление списка карточек"""
        category = self.category_var.get()
        
        # Очистка treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Заполнение карточками
        for card in self.flashcards[category]:
            known_status = "Да" if card.get('known', False) else "Нет"
            self.tree.insert('', 'end', values=(card['english'], card['russian'], card['example'], known_status))
    
    def edit_selected_card(self, event):
        """Редактирование выбранной карточки"""
        selection = self.tree.selection()
        if not selection:
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        category = self.category_var.get()
        
        # Находим карточку в данных
        for i, card in enumerate(self.flashcards[category]):
            if card['english'] == values[0]:
                # Создаем окно редактирования
                edit_window = tk.Toplevel(self.root)
                edit_window.title("Редактирование карточки")
                edit_window.geometry("400x300")
                
                ttk.Label(edit_window, text="Английское слово:").pack(pady=5)
                english_edit = ttk.Entry(edit_window, width=40)
                english_edit.insert(0, card['english'])
                english_edit.pack(pady=5)
                
                ttk.Label(edit_window, text="Русский перевод:").pack(pady=5)
                russian_edit = ttk.Entry(edit_window, width=40)
                russian_edit.insert(0, card['russian'])
                russian_edit.pack(pady=5)
                
                ttk.Label(edit_window, text="Пример использования:").pack(pady=5)
                example_edit = ttk.Entry(edit_window, width=40)
                example_edit.insert(0, card['example'])
                example_edit.pack(pady=5)
                
                known_var = tk.BooleanVar(value=card.get('known', False))
                known_check = ttk.Checkbutton(edit_window, text="Выучено", variable=known_var)
                known_check.pack(pady=5)
                
                def save_edits():
                    new_english = english_edit.get().strip()
                    new_russian = russian_edit.get().strip()
                    new_example = example_edit.get().strip()
                    
                    if not new_english or not new_russian:
                        messagebox.showerror("Ошибка", "Заполните английское слово и перевод!")
                        return
                    
                    # Проверка на уникальность при редактировании
                    if new_english != card['english'] and not self.is_english_word_unique(new_english, category, exclude_card=card):
                        messagebox.showerror("Ошибка", 
                                           f"Карточка с английским словом '{new_english}' уже существует в этой категории!")
                        return
                    
                    self.flashcards[category][i]['english'] = new_english
                    self.flashcards[category][i]['russian'] = new_russian
                    self.flashcards[category][i]['example'] = new_example
                    self.flashcards[category][i]['known'] = known_var.get()
                    
                    self.save_category_cards(category)
                    
                    # Обновляем части если они активны
                    if self.category_parts[category]["parts_enabled"]:
                        self.update_category_parts(category)
                    
                    self.update_card_list()
                    edit_window.destroy()
                    messagebox.showinfo("Успех", "Карточка обновлена!")
                
                ttk.Button(edit_window, text="Сохранить", command=save_edits).pack(pady=10)
                
                # Кнопка для предложения перевода
                ttk.Button(edit_window, text="Предложить перевод", 
                          command=lambda: self.suggest_translation_for_edit(english_edit, russian_edit, example_edit)).pack(pady=5)
                break
    
    def suggest_translation_for_edit(self, english_entry, russian_entry, example_entry):
        """Предложить перевод в окне редактирования"""
        english_word = english_entry.get().strip()
        if not english_word:
            messagebox.showwarning("Предупреждение", "Введите английское слово для перевода")
            return
        
        try:
            translator = Translator()
            translation = translator.translate(english_word, src='en', dest='ru')
            
            if translation and translation.text:
                current_text = russian_entry.get()
                if not current_text:
                    russian_entry.delete(0, tk.END)
                    russian_entry.insert(0, translation.text)
        
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось получить перевод: {str(e)}")
    
    def delete_selected_card(self):
        """Удаление выбранной карточки"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showerror("Ошибка", "Выберите карточку для удаления!")
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        category = self.category_var.get()
        
        if messagebox.askyesno("Подтверждение", "Удалить выбранную карточку?"):
            # Удаляем карточку
            self.flashcards[category] = [card for card in self.flashcards[category] if card['english'] != values[0]]
            self.save_category_cards(category)
            
            # Обновляем части если они активны
            if self.category_parts[category]["parts_enabled"]:
                self.update_category_parts(category)
            
            self.update_card_list()
    
    def mark_selected_known(self):
        """Отметить выбранную карточку как выученную"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showerror("Ошибка", "Выберите карточку!")
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        category = self.category_var.get()
        
        for card in self.flashcards[category]:
            if card['english'] == values[0]:
                card['known'] = True
                break
        
        self.save_category_cards(category)
        self.update_card_list()
    
    def mark_selected_unknown(self):
        """Снять отметку выученного с выбранной карточки"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showerror("Ошибка", "Выберите карточку!")
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        category = self.category_var.get()
        
        for card in self.flashcards[category]:
            if card['english'] == values[0]:
                card['known'] = False
                break
        
        self.save_category_cards(category)
        self.update_card_list()
    
    def start_study(self):
        """Начало изучения выбранной категории"""
        category = self.study_category_var.get()
        selected_part = self.study_part_var.get()
        
        if not self.flashcards[category]:
            messagebox.showerror("Ошибка", "В этой категории нет карточек для изучения!")
            return
        
        # Определяем какие карточки использовать
        if selected_part == "Все карточки":
            cards_to_study = self.flashcards[category].copy()
            self.current_part = None
        else:
            # Ищем выбранную часть
            self.current_part = selected_part
            cards_to_study = []
            if (category in self.category_parts and 
                self.category_parts[category]["parts_enabled"]):
                for part in self.category_parts[category]["parts"]:
                    if part["name"] == selected_part and part["enabled"]:
                        cards_to_study = part["cards"].copy()
                        break
        
        if not cards_to_study:
            messagebox.showerror("Ошибка", "Нет карточек для изучения в выбранной части!")
            return
        
        # Фильтрация карточек
        if self.only_unknown_var.get():
            cards_to_study = [card for card in cards_to_study if not card.get('known', False)]
            if not cards_to_study:
                messagebox.showinfo("Информация", "Все слова уже выучены!")
                return
        
        # Случайный порядок
        if self.random_order_var.get():
            random.shuffle(cards_to_study)
        
        self.current_category = category
        self.current_cards = cards_to_study
        self.current_index = 0
        self.is_flipped = False
        
        self.show_current_card()
        self.root.focus_set()
        # messagebox.showinfo("Управление", 
        #                    "Используйте стрелочки ← → для навигации\nSpace для переворота карточки\nK для отметки выученного")
    
    def show_current_card(self):
        """Показ текущей карточки"""
        if not self.current_cards:
            return
        
        card = self.current_cards[self.current_index]
        self.card_text.config(state='normal')
        self.card_text.delete(1.0, tk.END)
        
        # Добавляем информацию о части
        part_info = ""
        if self.current_part:
            part_info = f" ({self.current_part})"
        
        if not self.is_flipped:
            # Показываем английскую сторону
            self.card_text.insert(1.0, f"Слово:\n{card['english']}\n\n")
            if card['example']:
                self.card_text.insert(tk.END, f"Пример:\n{card['example']}")
            self.card_text.tag_add("center", "1.0", "end")
            self.card_text.tag_config("center", justify='center')
        else:
            # Показываем русскую сторону
            self.card_text.insert(1.0, f"Перевод:\n{card['russian']}\n\n")
            if card['example']:
                self.card_text.insert(tk.END, f"Пример:\n{card['example']}")
            self.card_text.tag_add("center", "1.0", "end")
            self.card_text.tag_config("center", justify='center')
        
        # Показываем номер карточки
        self.card_text.insert(tk.END, f"\n\n[{self.current_index + 1}/{len(self.current_cards)}]{part_info}")
        
        self.card_text.config(state='disabled')
        
        # Обновляем статус выученности
        if card.get('known', False):
            self.known_status.config(text="✓ Выучено", foreground="green")
        else:
            self.known_status.config(text="✗ Не выучено", foreground="red")
    
    def flip_card(self, event=None):
        """Переворот карточки"""
        if self.current_cards:
            self.is_flipped = not self.is_flipped
            self.show_current_card()
    
    def toggle_known(self, event=None):
        """Переключение статуса выученности текущей карточки"""
        if not self.current_cards:
            return
        
        card = self.current_cards[self.current_index]
        
        # Находим карточку в основном хранилище и обновляем статус
        for stored_card in self.flashcards[self.current_category]:
            if (stored_card['english'] == card['english'] and 
                stored_card['russian'] == card['russian']):
                stored_card['known'] = not stored_card.get('known', False)
                card['known'] = stored_card['known']
                break
        
        self.save_category_cards(self.current_category)
        self.show_current_card()
        
        # Если включен режим "только невыученные", удаляем карточку из текущего списка
        if self.only_unknown_var.get() and card['known']:
            self.current_cards.pop(self.current_index)
            if self.current_index >= len(self.current_cards):
                self.current_index = 0
            
            if not self.current_cards:
                messagebox.showinfo("Поздравляем!", "Вы выучили все слова в выбранной части!")
                return
        
        self.show_current_card()
    
    def next_card(self):
        """Следующая карточка"""
        if not self.current_cards:
            return
        
        self.current_index = (self.current_index + 1) % len(self.current_cards)
        self.is_flipped = False
        self.show_current_card()
    
    def previous_card(self):
        """Предыдущая карточка"""
        if not self.current_cards:
            return
        
        self.current_index = (self.current_index - 1) % len(self.current_cards)
        self.is_flipped = False
        self.show_current_card()

def main():
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()