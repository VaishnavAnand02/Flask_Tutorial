from flask import Flask,render_template

app = Flask(__name__)

@app.route("/blog")
def blog():
    posts = [
        {
            "title": "First Post",
            "author": "Alice",
            "content": "This is my first Flask post!"
        },
        {
            "title": "Second Post",
            "author": "Bob",
            "content": "I love Python and Flask."
        }
    ]
    return render_template("blog.html",posts = posts)

if __name__ == "__main__":
    app.run(debug=True)
    
