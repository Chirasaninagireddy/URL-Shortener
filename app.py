from flask import Flask, request, jsonify, redirect, render_template
from models import db, URL
from utils import generate_short_code
import validators

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/shorten", methods=["POST"])
def shorten_url():
    try:
        data = request.get_json()

        if not data or "url" not in data:
            return jsonify({"error": "URL is required"}), 400

        long_url = data.get("url")

        if not validators.url(long_url):
            return jsonify({"error": "Invalid URL"}), 400

        existing = URL.query.filter_by(long_url=long_url).first()
        if existing:
            return jsonify({
                "short_url": request.host_url + existing.short_code
            })

        short_code = generate_short_code()

        new_url = URL(
            long_url=long_url,
            short_code=short_code,
            visit_count=0
        )

        db.session.add(new_url)
        db.session.commit()

        return jsonify({
            "short_url": request.host_url + short_code
        })

    except Exception as e:
        return jsonify({"error": "Something went wrong"}), 500



@app.route("/<short_code>")
def redirect_url(short_code):
    try:
        url = URL.query.filter_by(short_code=short_code).first()

        if url is None:
            return jsonify({"error": "URL not found"}), 404

        url.visit_count += 1
        db.session.commit()

        return redirect(url.long_url)

    except Exception:
        return jsonify({"error": "Server error"}), 500



@app.route("/urls", methods=["GET"])
def get_urls():
    try:
        urls = URL.query.all()

        result = []

        for url in urls:
            result.append({
                "long_url": url.long_url,
                "short_code": url.short_code,
                "short_url": request.host_url + url.short_code,  # ⭐ FIXED
                "visit_count": url.visit_count,
                "created_at": str(url.created_at)
            })

        return jsonify(result)

    except Exception:
        return jsonify({"error": "Could not fetch URLs"}), 500


if __name__ == "__main__":
    app.run(debug=True)