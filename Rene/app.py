from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/works')
def works():
    return render_template('works.html')

@app.route('/touppercase', methods=['GET', 'POST'])
def touppercase():
    result = None
    if request.method == 'POST':
        input_string = request.form.get('inputString', '')
        result = input_string.upper()
    return render_template('touppercase.html', result=result)

@app.route('/areaOfcirle', methods=['GET', 'POST'])
def area_circle():
    result = None
    if request.method == 'POST':
        radius = request.form.get('radius', '')
        if radius:
            try:
                r = float(radius)
                import math
                result = math.pi * r ** 2
            except ValueError:
                result = "Invalid radius"
    return render_template('area_circle.html', result=result)

@app.route('/areaOfTriangle', methods=['GET', 'POST'])
def area_triangle():
    result = None
    if request.method == 'POST':
        base = request.form.get('base', '')
        height = request.form.get('height', '')
        if base and height:
            try:
                b = float(base)
                h = float(height)
                result = 0.5 * b * h
            except ValueError:
                result = "Invalid base or height"
    return render_template('area_triangle.html', result=result)

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == "__main__":
    app.run(debug=True)
