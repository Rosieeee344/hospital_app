from flask import Flask, render_template, request, jsonify
import mysql.connector
import random

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/test-permission', methods=['POST'])
def test_permission():
    action = request.json.get('action')
    
    # Set the credentials based on the action
    if 'doctor' in action:
        db_user = 'dr_ama'
        db_pass = 'StrongPass123!'
    else:
        db_user = 'reception1'
        db_pass = 'ReceptionPass456!'

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user=db_user,
            password=db_pass,
            database="HospitalDB"
        )
        cursor = conn.cursor()

        # Determine which SQL query to run based on the button clicked
        if action == 'receptionist_add_patient':
            # Random ID to avoid duplicate phone number errors
            rand_num = random.randint(1000, 9999)
            sql = f"INSERT INTO Patients (Name, DOB, Gender, PhoneNumber) VALUES ('Test Patient', '1990-01-01', 'M', '055{rand_num}')"
            success_msg = f"User '{db_user}' successfully registered a new patient."
            
        elif action == 'doctor_add_prescription':
            sql = "INSERT INTO Prescriptions (AppointmentID, Medication, Dosage) VALUES (1, 'Test Med', '10mg')"
            success_msg = f"User '{db_user}' successfully wrote a prescription."
            
        elif action == 'receptionist_add_prescription':
            sql = "INSERT INTO Prescriptions (AppointmentID, Medication, Dosage) VALUES (1, 'Hacker Med', '99mg')"
            success_msg = f"User '{db_user}' wrote a prescription." # This won't happen due to REVOKE

        cursor.execute(sql)
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return jsonify({"success": True, "message": success_msg})

    except mysql.connector.Error as err:
        return jsonify({"success": False, "message": f"Database blocked the action! {err}"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)