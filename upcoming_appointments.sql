USE student_health_management;

SELECT 
    a.appointment_id,
    s.first_name as student_first,
    s.last_name as student_last,
    ms.first_name as doctor_first,
    ms.last_name as doctor_last,
    a.appointment_date,
    a.appointment_time,
    a.status,
    a.reason
FROM 
    appointments a
JOIN 
    students s ON a.student_id = s.student_id
JOIN 
    medical_staff ms ON a.staff_id = ms.staff_id
WHERE 
    a.appointment_date >= CURDATE()
ORDER BY 
    a.appointment_date,
    a.appointment_time; 