from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return '<h1>Hello World :)</h1>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit and return the result."""
    return celsius * 9 / 5 + 32


@app.route('/temp/<celsius>')
def temperature(celsius):
    fahrenheit = celsius_to_fahrenheit(float(celsius))
    return f"{celsius}°C is {fahrenheit:.2f}°F"


if __name__ == '__main__':
    app.run()