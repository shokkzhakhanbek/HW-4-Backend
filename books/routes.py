from flask import Blueprint, render_template, request, abort, redirect, url_for
from models import Book

books_bp = Blueprint("books", __name__, url_prefix="/books")


@books_bp.get("/")
def books_index():
    page = request.args.get("page", "1")
    page = int(page) if page.isdigit() and int(page) > 0 else 1

    per_page = 10
    pagination = Book.query.order_by(Book.id.asc()).paginate(page=page, per_page=per_page, error_out=False)

    return render_template("books/index.html", pagination=pagination)


@books_bp.get("/<int:book_id>")
def books_show(book_id: int):
    book = Book.query.get(book_id)
    if not book:
        return "Not Found", 404
    return render_template("books/show.html", book=book)


@books_bp.get("/new")
def books_new_form():
    return render_template("books/new.html")


@books_bp.post("/")
def books_create():
    form = request.form

    title = (form.get("title") or "").strip()
    author = (form.get("author") or "").strip()
    year = (form.get("year") or "").strip()
    total_pages = (form.get("total_pages") or "").strip()
    genre = (form.get("genre") or "").strip()

    if not title or not author or not year.isdigit() or not total_pages.isdigit() or not genre:
        return render_template("books/new.html", error="Fill all fields correctly")

    book = Book(
        title=title,
        author=author,
        year=int(year),
        total_pages=int(total_pages),
        genre=genre,
    )
    book.save()

    return redirect(url_for("books.books_index"))