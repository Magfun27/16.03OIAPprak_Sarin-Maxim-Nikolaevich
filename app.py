from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = 'amogus228'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = 'filesystem'

VALID_USER = 'student'
VALID_PASS = 'cerber666'

books = [
    {
        "id": 1,
        "title": "Flask для начинающих",
        "category": "Книга",
        "author": "Иванов И.И.",
        "description": "Введение во Flask. Основы создания веб-приложений на Python."
    },
    {
        "id": 2,
        "title": "Python для профи",
        "category": "Книга",
        "author": "Петров П.П.",
        "description": "Продвинутые техники программирования на Python."
    },
    {
        "id": 3,
        "title": "Веб-разработка с Flask",
        "category": "Учебник",
        "author": "Сидоров С.С.",
        "description": "Создание современных веб-приложений с использованием Flask."
    }
]


@app.route('/')
def index():
    return render_template('index.html', books=books)


@app.route('/books')
def books_list():
    return render_template('books.html', books=books)


@app.route('/books/<int:book_id>')
def book_detail(book_id):
    book = None
    for item in books:
        if item["id"] == book_id:
            book = item
            break

    if book:
        return render_template('book_detail.html', book=book)
    else:
        return "Книга не найдена", 404


@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if 'username' not in session:
        return redirect(url_for('login', error='please_login'))

    if request.method == 'POST':
        new_id = max([book["id"] for book in books]) + 1
        new_book = {
            "id": new_id,
            "title": request.form['title'],
            "category": request.form['category'],
            "author": request.form['author'],
            "description": request.form['description']
        }
        books.append(new_book)
        return redirect(url_for('books_list'))

    return render_template('add_book.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = request.args.get('error')

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == VALID_USER and password == VALID_PASS:
            session['username'] = username
            session.permanent = True
            print(f"Пользователь {username} успешно вошел в систему")
            return redirect(url_for('add_book'))
        else:
            error = 'Неверное имя пользователя или пароль'
            return render_template('login.html', error=error)

    if error == 'please_login':
        error = 'Пожалуйста, войдите в систему для доступа к этой странице'

    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('index'))


@app.route('/check_session')
def check_session():
    if 'username' in session:
        return f"Вы вошли как: {session['username']}"
    else:
        return "Вы не авторизованы"


if __name__ == '__main__':
    app.run(debug=True)