from flask import Flask
from datetime import date

app = Flask(__name__)

@app.route('/date')
def get_current_date():
    favourite_pizza ={
        "John": "Pepperoni",
         "Alice": "Margherita", 
        "Bob": "Hawaiian"
    }

    return favourite_pizza
    return {"Date": date.today()}

if __name__ == '__main__':
    app.run(debug=True)