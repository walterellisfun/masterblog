from flask import Flask, render_template
import json

app = Flask(__name__)


def load_posts():
    """Load blog posts from JSON file."""
    try:
        with open('posts.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


@app.route('/')
def index():
    """Display all blog posts."""
    posts = load_posts()
    return render_template('index.html', posts=posts)


if __name__ == '__main__':
    app.run(debug=True)
