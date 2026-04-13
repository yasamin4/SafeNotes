from flask import Blueprint, render_template, request, redirect, session, flash
from backend.database.db import get_db

note_bp = Blueprint('notes', __name__)

@note_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user_id' not in session:
        flash("Please log in first.")
        return redirect('/')
    user_id = session['user_id']
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        title = request.form['title'].strip()
        content = request.form['content'].strip()
        if not title or not content:
            flash("Title and content cannot be empty.")
            cursor.execute(
                'SELECT id, title, content, created_at FROM notes WHERE user_id = ? ORDER BY created_at DESC',
                (user_id,)
            )
            notes = cursor.fetchall()
            return render_template('dashboard.html', notes=notes)
        cursor.execute(
            "INSERT INTO notes (user_id, title, content) VALUES (?, ?, ?)",
            (user_id, title, content)
        )
        db.commit()
        flash("Note added successfully.")
        return redirect('/dashboard')
    cursor.execute(
        'SELECT id, title, content, created_at FROM notes WHERE user_id = ? ORDER BY created_at DESC',
        (user_id,)
    )
    notes = cursor.fetchall()
    return render_template('dashboard.html', notes=notes)

@note_bp.route('/delete_note/<int:note_id>', methods=['POST'])
def delete_note(note_id):
    if 'user_id' not in session:
        flash("Please log in first.")
        return redirect('/')

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id = ? AND user_id = ?",
        (note_id, session['user_id'])
    )
    db.commit()

    flash("Note deleted successfully.")
    return redirect('/dashboard')

@note_bp.route('/edit_note/<int:note_id>', methods=['GET', 'POST'])
def edit_note(note_id):
    if 'user_id' not in session:
        flash("Please log in first.")
        return redirect('/')
    db = get_db()
    cursor = db.cursor()
    if request.method == 'GET':
        cursor.execute(
            "SELECT id, title, content FROM notes WHERE id = ? AND user_id = ?",
            (note_id, session['user_id'])
        )
        note = cursor.fetchone()
        if note:
            return render_template('edit_note.html', note=note)
        flash("Note not found.")
        return redirect('/dashboard')
    new_title = request.form['title'].strip()
    new_content = request.form['content'].strip()
    if not new_title or not new_content:
        flash("Title and content cannot be empty.")
        cursor.execute(
            "SELECT id, title, content FROM notes WHERE id = ? AND user_id = ?",
            (note_id, session['user_id'])
        )
        note = cursor.fetchone()
        return render_template('edit_note.html', note=note)
    cursor.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ? AND user_id = ?",
        (new_title, new_content, note_id, session['user_id'])
    )
    db.commit()
    flash("Note updated successfully.")
    return redirect('/dashboard')