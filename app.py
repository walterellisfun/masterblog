from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)


def load_posts():
    """Load blog posts from JSON file."""
    try:
        with open('posts.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_posts(posts):
    """Save blog posts to JSON file."""
    with open('posts.json', 'w') as f:
        json.dump(posts, f, indent=2)


@app.route('/')
def index():
    """Display all blog posts."""
    posts = load_posts()
    return render_template('index.html', posts=posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    """Add a new blog post."""
    if request.method == 'POST':
        posts = load_posts()

        # Generate new ID
        new_id = max([post.get('id', 0) for post in posts], default=0) + 1

        # Create new post
        new_post = {
            'id': new_id,
            'title': request.form['title'],
            'author': request.form['author'],
            'content': request.form['content'],
            'date': datetime.now().strftime('%Y-%m-%d')
        }

        posts.append(new_post)
        save_posts(posts)

        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    """Update an existing blog post."""
    posts = load_posts()
    post = next((p for p in posts if p.get('id') == post_id), None)

    if post is None:
        return "Post not found", 404

    if request.method == 'POST':
        post['title'] = request.form['title']
        post['author'] = request.form['author']
        post['content'] = request.form['content']

        save_posts(posts)
        return redirect(url_for('index'))

    return render_template('update.html', post=post)


@app.route('/delete/<int:post_id>')
def delete(post_id):
    """Delete a blog post."""
    posts = load_posts()
    posts = [p for p in posts if p.get('id') != post_id]
    save_posts(posts)

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
