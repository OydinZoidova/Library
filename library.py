class Library:
    def __init__(self, title, author, year):
        self.title=title
        self.author=author
        self.year=year
    def show(self):
        print(self.title, self.author, self.year)