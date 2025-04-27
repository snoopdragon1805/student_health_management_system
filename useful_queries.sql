-- 1. Find all students with upcoming appointments
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    a.appointment_date,
    a.appointment_time,
    CONCAT(ms.first_name, ' ', ms.last_name) AS doctor_name,
    a.reason
FROM appointments a
JOIN students s ON a.student_id = s.student_id
JOIN medical_staff ms ON a.staff_id = ms.staff_id
WHERE a.appointment_date >= CURDATE()
ORDER BY a.appointment_date, a.appointment_time;

-- 2. Get immunization compliance report
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    COUNT(CASE WHEN ir.status = 'Completed' THEN 1 END) AS completed_vaccines,
    COUNT(CASE WHEN ir.status = 'Pending' THEN 1 END) AS pending_vaccines,
    COUNT(CASE WHEN ir.status = 'Overdue' THEN 1 END) AS overdue_vaccines
FROM students s
LEFT JOIN immunization_records ir ON s.student_id = ir.student_id
GROUP BY s.student_id, student_name;

-- 3. View student's complete health history
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    hr.visit_date,
    CONCAT(ms.first_name, ' ', ms.last_name) AS doctor_name,
    hr.diagnosis,
    hr.treatment,
    hr.prescription
FROM health_records hr
JOIN students s ON hr.student_id = s.student_id
JOIN medical_staff ms ON hr.staff_id = ms.staff_id
WHERE s.student_id = 'S001'  -- Replace with desired student ID
ORDER BY hr.visit_date DESC;

-- 4. Find available appointment slots for a specific doctor
SELECT 
    ms.staff_id,
    CONCAT(ms.first_name, ' ', ms.last_name) AS doctor_name,
    a.appointment_date,
    a.appointment_time
FROM medical_staff ms
LEFT JOIN appointments a ON ms.staff_id = a.staff_id
WHERE ms.staff_id = 'M001'  -- Replace with desired doctor ID
    AND a.appointment_date >= CURDATE()
ORDER BY a.appointment_date, a.appointment_time;

-- 5. Get emergency contact information for students with specific conditions
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    s.emergency_contact_name,
    s.emergency_contact_number,
    hr.diagnosis,
    hr.visit_date
FROM students s
JOIN health_records hr ON s.student_id = hr.student_id
WHERE hr.diagnosis LIKE '%allergy%'  -- Replace with specific condition
ORDER BY hr.visit_date DESC;

-- 6. Generate immunization reminder report
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    ir.vaccine_name,
    ir.next_due_date,
    DATEDIFF(ir.next_due_date, CURDATE()) AS days_until_due
FROM immunization_records ir
JOIN students s ON ir.student_id = s.student_id
WHERE ir.next_due_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 30 DAY)
ORDER BY ir.next_due_date;

-- 7. Get staff workload report
SELECT 
    ms.staff_id,
    CONCAT(ms.first_name, ' ', ms.last_name) AS doctor_name,
    COUNT(DISTINCT a.appointment_id) AS total_appointments,
    COUNT(DISTINCT hr.record_id) AS total_health_records
FROM medical_staff ms
LEFT JOIN appointments a ON ms.staff_id = a.staff_id
LEFT JOIN health_records hr ON ms.staff_id = hr.staff_id
WHERE a.appointment_date >= CURDATE() - INTERVAL 30 DAY
GROUP BY ms.staff_id, doctor_name; 