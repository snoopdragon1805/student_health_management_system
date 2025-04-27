-- Create table for appointment tracking
CREATE TABLE IF NOT EXISTS appointment_tracking (
    tracking_id INT AUTO_INCREMENT PRIMARY KEY,
    appointment_id INT NOT NULL,
    student_id VARCHAR(10) NOT NULL,
    check_in_time DATETIME,
    check_out_time DATETIME,
    status ENUM('Scheduled', 'Checked In', 'In Progress', 'Completed', 'Cancelled', 'No Show') NOT NULL DEFAULT 'Scheduled',
    notes TEXT,
    FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

-- Add trigger to automatically create tracking record when appointment is created
DELIMITER //
CREATE TRIGGER after_appointment_insert
AFTER INSERT ON appointments
FOR EACH ROW
BEGIN
    INSERT INTO appointment_tracking (appointment_id, student_id, status)
    VALUES (NEW.appointment_id, NEW.student_id, 'Scheduled');
END//
DELIMITER ; 