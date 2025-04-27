# Student Health Management System (SHMS)

A comprehensive database management system for tracking and managing student health records, appointments, and immunizations.

## Features

- **Electronic Health Records (EHR)**
  - Centralized storage of student medical histories
  - Easy access to health information
  - Secure and organized data management

- **Appointment Management**
  - Online booking system
  - Staff scheduling
  - Appointment status tracking

- **Immunization Tracking**
  - Automated vaccine record keeping
  - Due date tracking
  - Compliance monitoring

## Database Schema

The system consists of the following main tables:

1. `students` - Stores student personal and contact information
2. `medical_staff` - Contains information about healthcare providers
3. `health_records` - Maintains student medical history and visit records
4. `appointments` - Manages appointment scheduling
5. `immunization_records` - Tracks student vaccination history

## Setup Instructions

1. **Prerequisites**
   - MySQL Server (version 8.0 or higher)
   - MySQL Workbench or any MySQL client

2. **Database Setup**
   ```sql
   -- Run the schema.sql file to create the database and tables
   mysql -u your_username -p < schema.sql
   ```

3. **Sample Queries**

   - View student health records:
   ```sql
   SELECT s.first_name, s.last_name, hr.visit_date, hr.diagnosis, hr.treatment
   FROM students s
   JOIN health_records hr ON s.student_id = hr.student_id
   WHERE s.student_id = 'STUDENT_ID';
   ```

   - Check immunization status:
   ```sql
   SELECT s.first_name, s.last_name, ir.vaccine_name, ir.status, ir.next_due_date
   FROM students s
   JOIN immunization_records ir ON s.student_id = ir.student_id
   WHERE ir.status = 'Pending' OR ir.status = 'Overdue';
   ```

   - View upcoming appointments:
   ```sql
   SELECT s.first_name, s.last_name, a.appointment_date, a.appointment_time, ms.first_name as doctor_first_name, ms.last_name as doctor_last_name
   FROM appointments a
   JOIN students s ON a.student_id = s.student_id
   JOIN medical_staff ms ON a.staff_id = ms.staff_id
   WHERE a.appointment_date >= CURDATE()
   ORDER BY a.appointment_date, a.appointment_time;
   ```

## Security Considerations

- All sensitive health information should be properly secured
- Implement proper access controls for different user roles
- Regular backups of the database should be maintained
- Follow HIPAA compliance guidelines for handling health data

## Future Enhancements

- Web interface for easy access
- Automated email notifications for appointments and immunizations
- Integration with school information systems
- Mobile application for students and staff
- Analytics dashboard for health trends 