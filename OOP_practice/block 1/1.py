class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1

    def open_book(self):
        print(f'Книга {self.title} открыта на странице {self.current_page}')

    def turn_page(self):
        self.current_page += 1
        print(f'Перелистнули на страницу {self.current_page}')

    def get_progress(self):
        print(f'Прочитано: {self.current_page / self.pages * 100:.1f}%')

book = Book('Война и мир', 'Л. Толстой', 1300)
book.open_book()
book.turn_page()
book.turn_page()
book.get_progress()
