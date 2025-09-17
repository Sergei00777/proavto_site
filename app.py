from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/podbor')
def podbor():
    return render_template('podbor.html')

@app.route('/expert')
def expert():
    return render_template('expert.html')

@app.route('/prices')
def prices():
    return render_template('prices.html')

@app.route('/vykup')
def vykup():
    return render_template('vykup.html')

@app.route('/diagnostika')
def diagnostika():
    return render_template('diagnostika.html')

@app.route('/naden')
def naden():
    return render_template('naden.html')

@app.route('/contacts')
def contacts():
    return render_template('contacts.html')

if __name__ == '__main__':
    app.run(debug=True)