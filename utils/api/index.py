from app import app

app.config['ENV'] = 'production'
app.config['DEBUG'] = False

if __name__ == '__main__':
    app.run()