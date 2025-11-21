import pandas as pd
from flask import Flask, render_template

app = Flask(__name__)

# --- Baca dan Siapkan Data ---
try:
    df = pd.read_csv('Iris.csv')

    data_list = df.head(20).to_dict(orient='records')
    column_names = df.columns.tolist()

except FileNotFoundError:
    data_list = []
    column_names = ["Error: File 'Iris.csv' tidak ditemukan."]

# ROUTE PBL0203
@app.route('/pbl0203')
def display_data():
    return render_template(
        'data_table.html',
        title='Tampilan Data Iris Species (PBL0203)',
        data=data_list,
        columns=column_names
    )

if __name__ == '__main__':
    app.run(debug=True)
