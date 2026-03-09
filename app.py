from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = '9bad96657c117af8b504c8ed' 

CURRENCIES = {
    "USD": {"name": "US Dollar", "country": "US"},
    "EUR": {"name": "Euro", "country": "EU"},
    "INR": {"name": "Indian Rupee", "country": "IN"},
    "GBP": {"name": "British Pound", "country": "GB"},
    "JPY": {"name": "Japanese Yen", "country": "JP"},
    "CAD": {"name": "Canadian Dollar", "country": "CA"},
    "AUD": {"name": "Australian Dollar", "country": "AU"},
    "CNY": {"name": "Chinese Yuan", "country": "CN"},
    "KRW": {"name": "South Korean Won", "country": "KR"},
}

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    last_updated = None
    
    if request.method == 'POST':
        base = request.form.get('base')
        target = request.form.get('target')
        
        # ERROR HANDLING: Wrap the float conversion in a try-except
        try:
            amount_input = request.form.get('amount')
            if not amount_input:
                result = "Please enter an amount."
            else:
                amount = float(amount_input)
                
                url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{base}/{target}"
                response = requests.get(url)
                data = response.json()
                
                if data.get('result') == 'success':
                    rate = data['conversion_rate']
                    result = f"{amount} {base} = {amount * rate:.2f} {target}"
                    last_updated = data.get('time_last_update_utc')
                else:
                    result = "Error: Unable to fetch rate."
        except ValueError:
            result = "Error: Please enter a valid number."
            
    return render_template('index.html', result=result, last_updated=last_updated, currencies=CURRENCIES)

if __name__ == '__main__':
    app.run(debug=True)