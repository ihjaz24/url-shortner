from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from dotenv import load_dotenv
import os
from utils import generate_short_code
from models import db, URLMap
import validators

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///urls.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

db.init_app(app)

# create DB tables when running for the first time
with app.app_context():
    db.create_all()

BASE_URL = os.getenv('BASE_URL', 'http://127.0.0.1:5000')

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', base_url=BASE_URL)

@app.route('/shorten', methods=['POST'])
def shorten():
    data = request.get_json() or request.form
    original_url = data.get('url', '').strip()

    if not original_url:
        return jsonify({'error': 'No URL provided.'}), 400

    # ensure scheme
    if not original_url.startswith(('http://','https://')):
        original_url = 'http://' + original_url

    # validate URL
    if not validators.url(original_url):
        return jsonify({'error': 'Invalid URL.'}), 400

    # try to reuse if existing
    existing = URLMap.query.filter_by(original=original_url).first()
    if existing:
        shortened = f"{BASE_URL}/{existing.short_code}"
        return jsonify({'short_url': shortened, 'short_code': existing.short_code})

    # generate unique short code
    for _ in range(5):
        code = generate_short_code(6)
        new = URLMap(original=original_url, short_code=code)
        db.session.add(new)
        try:
            db.session.commit()
            shortened = f"{BASE_URL}/{code}"
            return jsonify({'short_url': shortened, 'short_code': code})
        except IntegrityError:
            db.session.rollback()
            continue

    return jsonify({'error': 'Could not generate a unique short code, try again.'}), 500

@app.route('/<string:code>')
def redirect_short(code):
    mapping = URLMap.query.filter_by(short_code=code).first()
    if mapping:
        mapping.visits += 1
        db.session.commit()
        return redirect(mapping.original, code=302)
    # not found -> show index with message
    flash('Short URL not found.', 'danger')
    return redirect(url_for('index'))

@app.route('/admin', methods=['GET'])
def admin():
    # Simple admin page listing mappings (no auth for simplicity)
    urls = URLMap.query.order_by(URLMap.id.desc()).limit(200).all()
    return render_template('admin.html', urls=urls, base_url=BASE_URL)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
