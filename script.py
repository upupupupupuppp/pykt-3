def parse_line(line):
    isbn, title, author, quantity, price = line.strip().split('|')
    return [isbn, title, author, int(quantity), float(price)]


def get_books(filename):
    with open(filename, encoding='utf-8') as f:
        lines = f.readlines()[1:]
    return list(map(parse_line, lines))


def filtered_books(books, word):
    matched = filter(lambda b: word.lower() in b[1].lower(), books)
    return list(map(lambda b: [b[0], b[1] + ', ' + b[2], b[3], b[4]], matched))


def total_price(books):
    return list(map(lambda b: (b[0], b[2] * b[3]), books))


books = get_books("books.csv")
print(books)

py_books = filtered_books(books, "python")
print(py_books)

totals = total_price(py_books)
print(totals)
