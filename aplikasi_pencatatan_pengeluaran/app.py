from flask import Flask, request, jsonify, render_template, redirect, url_for, flash
from database import init_db, get_connection
from models import Expense
from datetime import date

app = Flask(__name__)
app.secret_key = "ubah-kunci-ini"
init_db()

@app.get("/")
def index():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM expenses ORDER BY expense_date DESC, id DESC").fetchall()
    expenses = [Expense.from_row(row) for row in rows]
    total = sum(item.amount for item in expenses)
    return render_template("index.html", expenses=expenses, total=total, today=date.today().isoformat())

@app.post("/expenses")
def add_expense():
    try:
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        amount = float(request.form.get("amount", "0"))
        expense_date = request.form.get("expense_date", "")
        if not title or not category or amount <= 0 or not expense_date:
            raise ValueError("Semua kolom wajib diisi dan jumlah harus lebih dari 0.")
        with get_connection() as conn:
            conn.execute("INSERT INTO expenses(title, category, amount, expense_date) VALUES (?, ?, ?, ?)",
                         (title, category, amount, expense_date))
        flash("Pengeluaran berhasil ditambahkan.", "success")
    except (ValueError, TypeError):
        flash("Input tidak valid. Periksa kembali data yang dimasukkan.", "error")
    return redirect(url_for("index"))

@app.post("/expenses/<int:expense_id>/delete")
def delete_expense(expense_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    flash("Data dihapus." if cur.rowcount else "Data tidak ditemukan.", "success" if cur.rowcount else "error")
    return redirect(url_for("index"))

# REST API: JSON
@app.get("/api/expenses")
def api_list_expenses():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM expenses ORDER BY expense_date DESC, id DESC").fetchall()
    return jsonify([Expense.from_row(row).to_dict() for row in rows]), 200

@app.post("/api/expenses")
def api_add_expense():
    try:
        data = request.get_json(silent=True) or {}
        title = str(data.get("title", "")).strip()
        category = str(data.get("category", "")).strip()
        amount = float(data.get("amount", 0))
        expense_date = str(data.get("expense_date", ""))
        if not title or not category or amount <= 0 or not expense_date:
            return jsonify({"error": "title, category, amount (>0), dan expense_date wajib valid"}), 400
        with get_connection() as conn:
            cur = conn.execute("INSERT INTO expenses(title, category, amount, expense_date) VALUES (?, ?, ?, ?)",
                               (title, category, amount, expense_date))
            row = conn.execute("SELECT * FROM expenses WHERE id = ?", (cur.lastrowid,)).fetchone()
        return jsonify(Expense.from_row(row).to_dict()), 201
    except (ValueError, TypeError):
        return jsonify({"error": "Format data tidak valid"}), 400
    except Exception:
        app.logger.exception("Gagal menyimpan pengeluaran")
        return jsonify({"error": "Terjadi kesalahan pada server"}), 500

@app.delete("/api/expenses/<int:expense_id>")
def api_delete_expense(expense_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    if cur.rowcount == 0:
        return jsonify({"error": "Pengeluaran tidak ditemukan"}), 404
    return jsonify({"message": "Pengeluaran berhasil dihapus"}), 200

@app.errorhandler(404)
def not_found(_):
    return jsonify({"error": "Endpoint atau halaman tidak ditemukan"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
