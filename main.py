import os
from flask import Flask, send_file, request, jsonify
from scraper import scrape_books_by_level, scrape_book_content

app = Flask(__name__)

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route("/api/books", methods=['GET'])
def api_books():
    level = request.args.get('level', 'All')
    allowed_levels = ['All', 'Beginner', 'Intermediate', 'Advanced', 'Proficient']
    if level not in allowed_levels:
        return jsonify({"error": f"Invalid level. Allowed values are: {', '.join(allowed_levels)}"}), 400

    books = scrape_books_by_level(level)
    
    if not books:
        return jsonify({"message": "No books found for the specified level or an error occurred.", "data": []})

    return jsonify({"data": books})

@app.route("/api/book_content", methods=['GET'])
def api_book_content():
    book_url = request.args.get('url')
    if not book_url:
        return jsonify({"error": "The 'url' query parameter is required."}), 400

    content = scrape_book_content(book_url)

    if not content:
        return jsonify({"message": "Could not scrape content for the provided URL. It might be invalid or the structure has changed.", "data": {}}), 404

    return jsonify({"data": content})

def main():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

if __name__ == "__main__":
    main()
