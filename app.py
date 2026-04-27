from flask import Flask, render_template, request, redirect
import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

app = Flask(__name__)

# =======================
# MYSQL CONNECTION
# =======================
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="lehlohonolo",
    database="university2"
)
cursor = conn.cursor(dictionary=True)

# =======================
# HOME
# =======================
@app.route('/')
def home():
    return render_template("index.html")


# =======================
# REGISTER STUDENT (MYSQL)
# =======================
@app.route('/register', methods=["POST", "GET"])
def register():
    if request.method == "POST":
        fullname = request.form["fullname"]
        email = request.form["email"]
        age = request.form["age"]
        course = request.form["course"]
        mark = request.form["mark"]

        cursor.execute("""
            INSERT INTO students2 (Fullname, Email, Age, Course, Mark)
            VALUES (%s, %s, %s, %s, %s)
        """, (fullname, email, age, course, mark))

        conn.commit()
        return redirect('/')

    return render_template("register.html")


# =======================
# TABLES (MYSQL + CSV)
# =======================
@app.route('/tables')
def tables():

    # MYSQL DATA
    cursor.execute("SELECT * FROM students2")
    mysql_data = cursor.fetchall()
    mysql_df = pd.DataFrame(mysql_data)

    # CSV DATA
    df = pd.read_csv("results.csv")

    return render_template(
        "tables.html",
        mysql_table=mysql_df.to_html(index=False),
        csv_table=df.to_html(index=False)
    )


# =======================
# CHARTS
# =======================
@app.route("/charts")
def charts():

    df = pd.read_csv("results.csv")

     # =========================
     # Line chart
    # =========================



    new_data = df[["FullName", "Mark"]]
    print(new_data)

    x = df["FullName"]   # FIXED
    y = df["Mark"]

    plt.plot(x, y, marker='o')  # optional marker for clarity
    plt.xticks(rotation=45)     # optional: rotate names if crowded
    plt.title("Student Marks Line Chart")
    plt.xlabel("Full Name")
    plt.ylabel("Marks")

    plt.tight_layout()
    plt.show()

    # =======================
    # PIE CHART
    # =======================
    plt.figure()
    plt.title("Course Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("static/pie.png")
    plt.close()

    return render_template("charts.html")


# =======================
# RUN APP
# =======================
if __name__ == "__main__":
    app.run(debug=True)