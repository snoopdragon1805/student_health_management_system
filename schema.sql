-- Create the database
CREATE DATABASE IF NOT EXISTS student_health_management;
USE student_health_management;

-- Students table
CREATE TABLE students (
    student_id VARCHAR(20) PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE NOT NULL,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    contact_number VARCHAR(15),
    email VARCHAR(100),
    address TEXT,
    emergency_contact_name VARCHAR(100),
    emergency_contact_number VARCHAR(15),
    blood_type VARCHAR(5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Medical staff table
CREATE TABLE medical_staff (
    staff_id VARCHAR(20) PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    specialization VARCHAR(100),
    contact_number VARCHAR(15),
    email VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Health records table
CREATE TABLE health_records (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    staff_id VARCHAR(20),
    visit_date DATE NOT NULL,
    diagnosis TEXT,
    treatment TEXT,
    prescription TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (staff_id) REFERENCES medical_staff(staff_id)
);

-- Appointments table
CREATE TABLE appointments (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    staff_id VARCHAR(20),
    appointment_date DATE NOT NULL,
    appointment_time TIME NOT NULL,
    status ENUM('Scheduled', 'Completed', 'Cancelled', 'No-show') DEFAULT 'Scheduled',
    reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (staff_id) REFERENCES medical_staff(staff_id)
);

-- Immunization records table
CREATE TABLE immunization_records (
    immunization_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    vaccine_name VARCHAR(100) NOT NULL,
    date_administered DATE,
    next_due_date DATE,
    status ENUM('Completed', 'Pending', 'Overdue') NOT NULL,
    administered_by VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (administered_by) REFERENCES medical_staff(staff_id)
);

-- Create indexes for better performance
CREATE INDEX idx_student_name ON students(first_name, last_name);
CREATE INDEX idx_appointment_date ON appointments(appointment_date);
CREATE INDEX idx_immunization_status ON immunization_records(status);
CREATE INDEX idx_health_record_date ON health_records(visit_date); 