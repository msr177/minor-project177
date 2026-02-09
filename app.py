from flask import Flask, render_template, request, redirect
import mysql.connector
app = Flask(__name__)
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="pathuu098", 
        database="webapp_db"
    )
@app.route("/")
def home():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    all_users = cursor.fetchall()
    conn.close()
    return render_template("index.html", users=all_users)
@app.route('/add',methods=['POST'])
def add_user():
    name=request.form['name']
    email=request.form['email']
    conn= get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
    conn.commit()
    conn.close()
    return redirect("/")
@app.route("/delete/<int:id>")
def delete_user(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True, port=5001)