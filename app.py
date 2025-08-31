from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import io, base64

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/generate', methods=['POST'])
def generate():
    chart_type = request.form['chart']
    
    # Get user input data
    x_values = request.form['x_values']
    y_values = request.form['y_values']

    # Convert string input → list of numbers
    x = [int(i) for i in x_values.split(",")]
    y = [int(i) for i in y_values.split(",")]

    plt.clf()
    if chart_type == "bar":
        plt.bar(x, y, color="skyblue")
    elif chart_type == "line":
        plt.plot(x, y, marker="o", color="green")
    elif chart_type == "pie":
        plt.pie(y, labels=x, autopct="%1.1f%%")

    # Save graph as image
    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    graph_url = base64.b64encode(img.getvalue()).decode()

    return render_template("result.html", graph=graph_url)

if __name__ == '__main__':
    app.run(debug=True)
