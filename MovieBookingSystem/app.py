from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database connection function
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="VRP@2004",  # Add your MySQL password
        database="moviedb"
    )

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# View Movies
@app.route('/movies')
def view_movies():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Movies")
    movies = cursor.fetchall()
    conn.close()
    return render_template('view_movies.html', movies=movies)

# View Shows
@app.route('/shows')
def view_shows():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT Shows.show_id, Movies.title, Shows.show_time 
        FROM Shows 
        JOIN Movies ON Shows.movie_id = Movies.movie_id
    """)
    shows = cursor.fetchall()
    conn.close()
    return render_template('view_shows.html', shows=shows)

# View Customers
@app.route('/customers')
def view_customers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Customers")
    customers = cursor.fetchall()
    conn.close()
    return render_template('view_customers.html', customers=customers)

# Select Seats for a Show (GET and POST)
@app.route('/select-seats/<int:show_id>', methods=['GET', 'POST'])
def select_seats(show_id):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        selected_seats = request.form.getlist('seats')
        customer_id = request.form['customer_id']

        for seat_id in selected_seats:
            cursor.execute("""
                UPDATE Seats
                SET is_booked = 1, customer_id = %s
                WHERE seat_id = %s AND show_id = %s
            """, (customer_id, seat_id, show_id))

        conn.commit()
        conn.close()
        return redirect(url_for('view_bookings'))

    cursor.execute("SELECT seat_id, seat_label FROM Seats WHERE show_id = %s AND is_booked = 0", (show_id,))
    seats = cursor.fetchall()

    cursor.execute("SELECT customer_id, name FROM Customers")
    customers = cursor.fetchall()

    conn.close()
    return render_template('select_seats.html', show_id=show_id, seats=seats, customers=customers)

# View Bookings
@app.route('/bookings')
def view_bookings():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT C.name, M.title, S.show_time, Se.seat_label
        FROM Seats Se
        JOIN Shows S ON Se.show_id = S.show_id
        JOIN Movies M ON S.movie_id = M.movie_id
        JOIN Customers C ON Se.customer_id = C.customer_id
        WHERE Se.is_booked = 1
    """)
    bookings = cursor.fetchall()
    conn.close()
    return render_template('view_bookings.html', bookings=bookings)

if __name__ == '__main__':
    app.run(debug=True)
