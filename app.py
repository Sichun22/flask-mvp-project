from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "<h1>我的 Flask 專案成功了！</h1>"

if __name__ == '__main__':
    app.run(debug=True)
    