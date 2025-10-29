from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host='y-7h2v.h.filess.io',
        user='BUS TICKET BOOKING_companyhow',
        password='64c08a7c73c486ae1aa27b6000e91d257f161d80',
        database='BUS TICKET BOOKING_companyhow',
        port='61002'
    )

@app.route('/')
def index():
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM Bus_Tickets_List")
    tickets = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('index.html', tickets=tickets)

@app.route('/insert', methods=['GET', 'POST'])
def insert_ticket():
    if request.method == 'POST':
        passenger_name = request.form['passenger_name']
        bus_number = request.form['bus_number']
        source = request.form['source']
        destination = request.form['destination']
        date_of_journey = request.form['date_of_journey']
        seat_number = request.form['seat_number']
        status = request.form['status']

        db = get_connection()
        cursor = db.cursor()
        cursor.execute('''INSERT INTO Bus_Tickets_List VALUES (%s,%s,%s,%s,%s,%s,%s)''',
                       (passenger_name, bus_number, source, destination, date_of_journey, seat_number, status))
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('index'))
    return render_template('insert.html')

@app.route('/update', methods=['GET', 'POST'])
def update_ticket():
    if request.method == 'POST':
        seat_number = request.form['seat_number']
        new_status = request.form['status']

        db = get_connection()
        cursor = db.cursor()
        cursor.execute("UPDATE Bus_Tickets_List SET status=%s WHERE seat_number=%s", (new_status, seat_number))
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('index'))
    return render_template('update.html')

@app.route('/delete', methods=['GET', 'POST'])
def delete_ticket():
    if request.method == 'POST':
        seat_number = request.form['seat_number']
        db = get_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM Bus_Tickets_List WHERE seat_number=%s", (seat_number,))
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('index'))
    return render_template('delete.html')

if __name__ == '__main__':
    app.run(debug=True)
