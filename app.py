from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Dhibiksha@030507",
        database="co2_project"
    )

    cursor = conn.cursor()

    if request.method == "POST":
        electricity = request.form["electricity"]
        fuel = request.form["fuel"]
        waste = request.form["waste"]

        carbon = (float(electricity) * 0.82) + \
                 (float(fuel) * 2.3) + \
                 (float(waste) * 0.5)

        month = request.form["month"]
        area = request.form["area"]

        cursor.execute(
            "INSERT INTO carbon_data(month, area, electricity, fuel, waste, carbon) VALUES (%s,%s,%s,%s,%s,%s)",
            (month, area, electricity, fuel, waste, carbon)
        )

        conn.commit()

        return redirect("/")

    cursor.execute("SELECT * FROM carbon_data")
    data = cursor.fetchall()

    total_carbon = sum(row[6] for row in data)
    total_electricity = sum(row[3] for row in data)
    total_waste = sum(row[5] for row in data)

    cursor.close()
    conn.close()

    return render_template(
        "index.html",
        data=data,
        total_carbon=total_carbon,
        total_electricity=total_electricity,
        total_waste=total_waste
    )


@app.route("/delete/<int:id>")
def delete(id):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Dhibiksha@030507",
        database="co2_project"
    )

    cursor = conn.cursor()

    cursor.execute("DELETE FROM carbon_data WHERE id=%s", (id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)