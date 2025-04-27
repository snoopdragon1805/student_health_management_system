-- Additional students
INSERT INTO students (student_id, first_name, last_name, date_of_birth, gender, contact_number, email, emergency_contact_name, emergency_contact_number, blood_type)
VALUES
('S004', 'Emily', 'Chen', '2001-07-12', 'Female', '4567890123', 'emily.chen@university.edu', 'Michael Chen', '9876543210', 'A+'),
('S005', 'David', 'Kim', '2000-11-25', 'Male', '5678901234', 'david.kim@university.edu', 'Sarah Kim', '8765432109', 'B+'),
('S006', 'Sophia', 'Patel', '2002-03-18', 'Female', '6789012345', 'sophia.patel@university.edu', 'Raj Patel', '7654321098', 'O+'),
('S007', 'Lucas', 'Garcia', '2001-09-05', 'Male', '7890123456', 'lucas.garcia@university.edu', 'Maria Garcia', '6543210987', 'AB+'),
('S008', 'Ava', 'Wilson', '2002-01-30', 'Female', '8901234567', 'ava.wilson@university.edu', 'James Wilson', '5432109876', 'A-'),
('S009', 'Ethan', 'Nguyen', '2000-12-15', 'Male', '9012345678', 'ethan.nguyen@university.edu', 'Linda Nguyen', '4321098765', 'B-'),
('S010', 'Isabella', 'Martinez', '2001-04-22', 'Female', '0123456789', 'isabella.martinez@university.edu', 'Carlos Martinez', '3210987654', 'O-'),
('S011', 'Noah', 'Anderson', '2002-06-08', 'Male', '1234567890', 'noah.anderson@university.edu', 'Jennifer Anderson', '2109876543', 'A+'),
('S012', 'Mia', 'Thompson', '2001-08-14', 'Female', '2345678901', 'mia.thompson@university.edu', 'Robert Thompson', '1098765432', 'B+'),
('S013', 'Liam', 'Brown', '2000-10-03', 'Male', '3456789012', 'liam.brown@university.edu', 'Patricia Brown', '0987654321', 'O+');

-- Additional medical staff
INSERT INTO medical_staff (staff_id, first_name, last_name, specialization, contact_number, email)
VALUES
('M004', 'Dr. Jennifer', 'Lee', 'Dermatology', '7890123456', 'jennifer.lee@university.edu'),
('M005', 'Dr. Michael', 'Taylor', 'Orthopedics', '8901234567', 'michael.taylor@university.edu'),
('M006', 'Dr. Sarah', 'Clark', 'Psychiatry', '9012345678', 'sarah.clark@university.edu');

-- Additional health records
INSERT INTO health_records (student_id, staff_id, visit_date, diagnosis, treatment, prescription)
VALUES
('S004', 'M001', '2023-05-10', 'Seasonal allergies', 'Antihistamines', 'Loratadine 10mg'),
('S004', 'M002', '2023-06-15', 'Sprained wrist', 'RICE protocol', 'Ibuprofen 400mg'),
('S005', 'M003', '2023-04-20', 'Common cold', 'Rest and hydration', 'Acetaminophen 500mg'),
('S006', 'M004', '2023-07-05', 'Acne', 'Topical treatment', 'Benzoyl peroxide 5%'),
('S007', 'M005', '2023-08-12', 'Knee pain', 'Physical therapy', 'Naproxen 500mg'),
('S008', 'M006', '2023-09-18', 'Anxiety', 'Counseling', 'Sertraline 50mg'),
('S009', 'M001', '2023-10-22', 'Strep throat', 'Antibiotics', 'Amoxicillin 500mg'),
('S010', 'M002', '2023-11-30', 'Asthma', 'Inhaler', 'Albuterol inhaler'),
('S011', 'M003', '2023-12-15', 'Flu', 'Rest and fluids', 'Oseltamivir 75mg'),
('S012', 'M004', '2024-01-20', 'Eczema', 'Topical steroids', 'Hydrocortisone 1%'),
('S013', 'M005', '2024-02-25', 'Back pain', 'Physical therapy', 'Acetaminophen 500mg');

-- Additional appointments
INSERT INTO appointments (student_id, staff_id, appointment_date, appointment_time, status, reason)
VALUES
('S004', 'M001', '2024-04-10', '09:30:00', 'Scheduled', 'Follow-up for allergies'),
('S005', 'M002', '2024-04-11', '10:00:00', 'Scheduled', 'Annual check-up'),
('S006', 'M003', '2024-04-12', '11:00:00', 'Scheduled', 'Vaccination'),
('S007', 'M004', '2024-04-13', '14:00:00', 'Scheduled', 'Skin condition'),
('S008', 'M005', '2024-04-14', '15:30:00', 'Scheduled', 'Knee evaluation'),
('S009', 'M006', '2024-04-15', '09:00:00', 'Scheduled', 'Counseling session'),
('S010', 'M001', '2024-04-16', '10:30:00', 'Scheduled', 'Asthma check-up'),
('S011', 'M002', '2024-04-17', '13:00:00', 'Scheduled', 'Physical exam'),
('S012', 'M003', '2024-04-18', '14:30:00', 'Scheduled', 'Immunization'),
('S013', 'M004', '2024-04-19', '15:00:00', 'Scheduled', 'Dermatology consultation');

-- Additional immunization records
INSERT INTO immunization_records (student_id, vaccine_name, date_administered, next_due_date, status, administered_by)
VALUES
('S004', 'MMR', '2022-03-15', '2027-03-15', 'Completed', 'M003'),
('S004', 'Tetanus', '2022-08-20', '2027-08-20', 'Completed', 'M003'),
('S004', 'Hepatitis B', '2022-05-10', '2027-05-10', 'Completed', 'M003'),
('S005', 'MMR', '2022-04-25', '2027-04-25', 'Completed', 'M003'),
('S005', 'Tetanus', '2022-09-30', '2027-09-30', 'Completed', 'M003'),
('S006', 'MMR', '2022-06-15', '2027-06-15', 'Completed', 'M003'),
('S006', 'Tetanus', '2022-11-20', '2027-11-20', 'Completed', 'M003'),
('S007', 'MMR', '2022-07-05', '2027-07-05', 'Completed', 'M003'),
('S007', 'Tetanus', '2022-12-10', '2027-12-10', 'Completed', 'M003'),
('S008', 'MMR', '2022-08-25', '2027-08-25', 'Completed', 'M003'),
('S008', 'Tetanus', '2023-01-30', '2028-01-30', 'Completed', 'M003'),
('S009', 'MMR', '2022-09-15', '2027-09-15', 'Completed', 'M003'),
('S009', 'Tetanus', '2023-02-20', '2028-02-20', 'Completed', 'M003'),
('S010', 'MMR', '2022-10-05', '2027-10-05', 'Completed', 'M003'),
('S010', 'Tetanus', '2023-03-25', '2028-03-25', 'Completed', 'M003'),
('S011', 'MMR', '2022-11-20', '2027-11-20', 'Completed', 'M003'),
('S011', 'Tetanus', '2023-04-30', '2028-04-30', 'Completed', 'M003'),
('S012', 'MMR', '2022-12-15', '2027-12-15', 'Completed', 'M003'),
('S012', 'Tetanus', '2023-05-20', '2028-05-20', 'Completed', 'M003'),
('S013', 'MMR', '2023-01-10', '2028-01-10', 'Completed', 'M003'),
('S013', 'Tetanus', '2023-06-25', '2028-06-25', 'Completed', 'M003'); 