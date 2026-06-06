from flask import Flask, render_template, request

from db_config import get_db_connection

app = Flask(__name__)

#HTML pages
@app.route('/')
def home():
    return render_template('home.html')


@app.route('/customers')
def customers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("SELECT * FROM customer")
    customers = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("customers.html", customers=customers)


@app.route('/drivers')
def drivers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("SELECT * FROM driver")
    drivers = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("drivers.html", drivers=drivers)


@app.route('/trucks')
def trucks():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("SELECT * FROM truck")
    trucks = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("trucks.html", trucks=trucks)


@app.route('/reservations')
def reservations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("SELECT * FROM reservation")
    reservations = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("reservations.html", reservations=reservations)


@app.route('/missions')
def missions():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("""
        SELECT 
            m.MissionID,
            m.ReservationID,
            m.DriverID,
            m.TruckID,
            m.RDVLocation,
            m.PlannedStartDate,
            m.PlannedEndDate,
            m.Status,

            ms.SheetID,
            ms.MissionStart,
            ms.MissionEnd

        FROM mission m
        LEFT JOIN mission_sheet ms 
            ON m.MissionID = ms.MissionID
    """)
    missions = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("missions.html", missions=missions)


@app.route('/invoices')
def invoices():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("SELECT * FROM invoice")
    invoices = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("invoices.html", invoices=invoices)


@app.route('/payments')
def payments():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # VERY IMPORTANT

    cursor.execute("SELECT * FROM payment")
    payments = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("payments.html", payments=payments)


@app.route('/queries')
def queries():
    return render_template('queries.html')


@app.route('/transactions')
def transactions():
    return render_template('transactions.html')

#queries

@app.route('/query/business-customers')
def business_customers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT CustomerID, CustomerType, Name, BusinessName, Email
        FROM customer
        WHERE LOWER(CustomerType) = 'business'
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Business Customers', results=results)

@app.route('/query/reservations-over-1')
def reservations_over_1():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT *
        FROM reservation
        WHERE ReservationID > 1
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Reservations ID > 1', results=results)

@app.route('/query/drivers-vehicles-missions')
def drivers_vehicles_missions():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT DISTINCT d.DriverID, d.Name AS DriverName, t.TruckID, t.Type, t.LicensePlate
        FROM mission m
        JOIN driver d ON m.DriverID = d.DriverID
        JOIN truck t ON m.TruckID = t.TruckID
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Drivers and Vehicles in Missions', results=results)

@app.route('/query/missions-date-range')
def missions_date_range():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
      select 
    m.missionID,
    m.rDVLocation,
    m.status,
    m.plannedStartDate,
    m.plannedEndDate,
    d.name,
    t.Brand,
    t.type
    from mission m, driver d, truck t
    where m.driverID = d.driverID
  and m.truckID = t.truckID
  and m.plannedStartDate between '2026-03-11' and '2026-03-18'
    order by m.plannedStartDate;

    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Missions in Date Range', results=results)

@app.route('/query/unpaid-invoices')
def unpaid_invoices():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
    SELECT  c.CustomerID, i.InvoiceID, i.ReservationID, c.Name, c.BusinessName, i.TotalAmount
    FROM invoice i
    JOIN reservation r ON i.ReservationID = r.ReservationID
    JOIN customer c ON r.CustomerID = c.CustomerID
    WHERE i.Status = 'unpaid';
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Unpaid Invoices', results=results)

@app.route('/query/drivers-GMC')
def drivers_GMC():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT DISTINCT d.DriverID, d.Name
        FROM mission m
        JOIN driver d ON m.DriverID = d.DriverID
        JOIN truck t ON m.TruckID = t.TruckID
        WHERE t.Brand = 'GMC'
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Drivers Who Drove GMC', results=results)

@app.route('/query/invoices-over-1000')
def invoices_over_1000():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT c.CustomerID, i.InvoiceID, c.Name, c.BusinessName, i.TotalAmount
        FROM customer c
        JOIN reservation r ON c.CustomerID = r.CustomerID
        JOIN invoice i ON r.ReservationID = i.ReservationID
        WHERE i.TotalAmount > 1000
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Invoices Over $1000', results=results)

@app.route('/query/customer-invoice-count')
def customer_invoice_count():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT c.CustomerID, c.Name, c.BusinessName, COUNT(i.InvoiceID) AS InvoiceCount
        FROM customer c
        JOIN reservation r ON c.customerID = r.CustomerID
        LEFT JOIN invoice i ON r.ReservationID = i.ReservationID
        GROUP BY c.CustomerID, c.Name, c.BusinessName
    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='Customer Invoice Count', results=results)

@app.route('/query/high-mileage-drivers')
def high_mileage_drivers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT d.DriverID, d.Name, SUM(ms.OdometerEnd - ms.OdometerStart) AS TotalMileage
        FROM mission m
        JOIN driver d ON m.DriverID = d.DriverID
        JOIN mission_sheet ms ON m.MissionID = ms.MissionID
        where m.PlannedStartDate >= '2026-02-01'
        and m.PlannedEndDate <= '2026-03-31'
        and (ms.OdometerEnd - ms.OdometerStart) > 7000;

    """
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('query_results.html', title='High Mileage Drivers', results=results)

@app.route('/cancel-mission', methods=['GET', 'POST'])
def cancel_mission():
    message = None

    if request.method == 'POST':
        mission_id = request.form['mission_id']

        conn = get_db_connection()
        cursor = conn.cursor()

        sql = """
            UPDATE mission
            SET Status = 'cancelled'
            WHERE MissionID = %s
        """
        cursor.execute(sql, (mission_id,))
        conn.commit()

        if cursor.rowcount > 0:
            message = "Mission cancelled successfully."
        else:
            message = "Mission not found."

        cursor.close()
        conn.close()

    return render_template('cancel_mission.html', message=message)

@app.route('/update-mission')
def update_mission():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        cursor.execute("""
            UPDATE mission
            SET PlannedStartDate = '2026-04-10 08:00:00',
                PlannedEndDate = '2026-04-12 16:00:00'
            WHERE MissionID = 7
        """)

        conn.commit()

        cursor.execute("""
            SELECT MissionID, ReservationID, TruckID, DriverID, RDVLocation, Status,
                   PlannedStartDate, PlannedEndDate
            FROM mission
            WHERE MissionID = 7
        """)
        missions = cursor.fetchall()

        message = "Mission updated successfully."

    except Exception as e:
        conn.rollback()
        missions = []
        message = f"Error: {e}"

    finally:
        cursor.close()
        conn.close()

    return render_template('update_mission.html', missions=missions, message=message)

@app.route('/invoice/<int:invoice_id>')
def invoice_details(invoice_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT 
        il.InvoiceID,
        il.MissionID,
        il.DurationCharge,
        il.KMCharge,
        m.TruckID,
        t.CostPerHour,
        t.CostPerKM
    FROM invoice_line il
    JOIN mission m ON il.MissionID = m.MissionID
    JOIN truck t ON m.TruckID = t.TruckID
    WHERE il.InvoiceID = %s
    """
    cursor.execute(query, (invoice_id,))
    invoice_lines = cursor.fetchall()

    total_query = """
        SELECT SUM(DurationCharge + KMCharge) AS TotalAmount
        FROM invoice_line
        WHERE InvoiceID = %s
        """

    cursor.execute(total_query, (invoice_id,))
    total = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        'invoice_details.html',
        invoice_id=invoice_id,
        invoice_lines=invoice_lines,
        total_amount=total['TotalAmount'] if total['TotalAmount'] else 0
    )

@app.route('/reservation/<int:reservation_id>')
def reservation_missions(reservation_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM mission
    WHERE ReservationID = %s
    """
    cursor.execute(query, (reservation_id,))
    missions = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        'reservation_missions.html',
        reservation_id=reservation_id,
        missions=missions
    )

if __name__ == '__main__':
    app.run(debug=True)