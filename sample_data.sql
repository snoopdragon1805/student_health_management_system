-- Insert sample students
INSERT INTO students (student_id, first_name, last_name, date_of_birth, gender, contact_number, email, emergency_contact_name, emergency_contact_number, blood_type)
VALUES
('S001', 'John', 'Doe', '2000-05-15', 'Male', '1234567890', 'john.doe@university.edu', 'Jane Doe', '0987654321', 'O+'),
('S002', 'Jane', 'Smith', '2001-03-22', 'Female', '2345678901', 'jane.smith@university.edu', 'John Smith', '9876543210', 'A+'),
('S003', 'Michael', 'Johnson', '1999-11-30', 'Male', '3456789012', 'michael.johnson@university.edu', 'Sarah Johnson', '8765432109', 'B+');

-- Insert sample medical staff
INSERT INTO medical_staff (staff_id, first_name, last_name, specialization, contact_number, email)
VALUES
('M001', 'Dr. Sarah', 'Williams', 'General Medicine', '4567890123', 'sarah.williams@university.edu'),
('M002', 'Dr. Robert', 'Brown', 'Pediatrics', '5678901234', 'robert.brown@university.edu'),
('M003', 'Dr. Emily', 'Davis', 'Immunology', '6789012345', 'emily.davis@university.edu');

-- Insert sample health records
INSERT INTO health_records (student_id, staff_id, visit_date, diagnosis, treatment, prescription)
VALUES
('S001', 'M001', '2023-01-15', 'Common cold', 'Rest and hydration', 'Acetaminophen 500mg'),
('S002', 'M002', '2023-02-20', 'Allergic reaction', 'Antihistamines', 'Loratadine 10mg'),
('S003', 'M001', '2023-03-10', 'Sprained ankle', 'RICE protocol', 'Ibuprofen 400mg');

-- Insert sample appointments
INSERT INTO appointments (student_id, staff_id, appointment_date, appointment_time, status, reason)
VALUES
('S001', 'M001', '2023-04-15', '09:00:00', 'Scheduled', 'Regular check-up'),
('S002', 'M002', '2023-04-16', '10:30:00', 'Scheduled', 'Vaccination'),
('S003', 'M003', '2023-04-17', '14:00:00', 'Scheduled', 'Follow-up');

-- Insert sample immunization records
INSERT INTO immunization_records (student_id, vaccine_name, date_administered, next_due_date, status, administered_by)
VALUES
('S001', 'MMR', '2022-01-15', '2027-01-15', 'Completed', 'M003'),
('S001', 'Tetanus', '2022-06-20', '2027-06-20', 'Completed', 'M003'),
('S002', 'MMR', '2022-03-10', '2027-03-10', 'Completed', 'M003'),
('S002', 'Tetanus', '2022-09-15', '2027-09-15', 'Completed', 'M003'),
('S003', 'MMR', '2022-05-25', '2027-05-25', 'Completed', 'M003'),
('S003', 'Tetanus', '2022-11-30', '2027-11-30', 'Completed', 'M003'); 