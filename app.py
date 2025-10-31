from flask import Flask, request, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    # Render the homepage with the form
    return render_template('index.html', diff=None)

@app.route('/date-difference')
def date_difference():
    # Get dates from query parameters
    date1_str = request.args.get('date1')
    date2_str = request.args.get('date2')

    # If any date is missing, just reload the form
    if not date1_str or not date2_str:
        return render_template('index.html', diff=None)

    # Convert to datetime objects
    fmt = "%Y-%m-%d"
    date1 = datetime.strptime(date1_str, fmt)
    date2 = datetime.strptime(date2_str, fmt)

    # Calculate difference
    diff_days = (date2 - date1).days

    # Send data back to the template
    return render_template('index.html', diff=diff_days, date1=date1_str, date2=date2_str)

if __name__ == '__main__':
    app.run(debug=True)
