import os
import logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters, ConversationHandler
import mysql.connector
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging with more detail
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.DEBUG  # Changed to DEBUG for more information
)
logger = logging.getLogger(__name__)

# Conversation states
STUDENT_ID = 1
BOOKING_DATE = 1
BOOKING_TIME = 2
BOOKING_REASON = 3
BOOKING_CONFIRM = 4
CANCEL_CONFIRM = 5

# Database connection
def get_db_connection():
    try:
        logger.info("Attempting to connect to database...")
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password=os.getenv("MYSQL_PASSWORD"),
            database="student_health_management"
        )
        logger.info("Successfully connected to database")
        return conn
    except Exception as e:
        logger.error(f"Database connection error: {str(e)}")
        raise

def get_student_list():
    """Get list of all students for validation."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT student_id, first_name, last_name FROM students")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return students

# Command handlers
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    logger.info(f"Start command received from user {update.effective_user.id}")
    
    # Get list of students
    students = get_student_list()
    
    # Create keyboard with student options
    keyboard = []
    for student in students:
        keyboard.append([InlineKeyboardButton(
            f"{student['student_id']} - {student['first_name']} {student['last_name']}",
            callback_data=f"select_student_{student['student_id']}"
        )])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        'Welcome to Student Health Management System!\n'
        'Please select your student ID:',
        reply_markup=reply_markup
    )
    return STUDENT_ID

async def student_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle student selection."""
    query = update.callback_query
    await query.answer()
    
    # Extract student ID from callback data
    student_id = query.data.split('_')[-1]
    context.user_data['student_id'] = student_id
    
    # Get student name for confirmation
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT first_name, last_name FROM students WHERE student_id = %s", (student_id,))
    student = cursor.fetchone()
    cursor.close()
    conn.close()
    
    # Create main menu keyboard
    keyboard = [
        [InlineKeyboardButton("View Appointments", callback_data='view_appointments')],
        [InlineKeyboardButton("Book Appointment", callback_data='book_appointment')],
        [InlineKeyboardButton("Cancel Appointment", callback_data='cancel_appointment')],
        [InlineKeyboardButton("View Health Records", callback_data='view_records')],
        [InlineKeyboardButton("View Immunization Records", callback_data='view_immunization')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        f"Welcome, {student['first_name']} {student['last_name']}!\n"
        "Please select an option:",
        reply_markup=reply_markup
    )
    return ConversationHandler.END

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /help is issued."""
    help_text = """
Available commands:
/start - Start the bot
/help - Show this help message
/view_appointments - View your appointments
/book_appointment - Book a new appointment
/view_records - View your health records
/view_immunization - View your immunization records
    """
    await update.message.reply_text(help_text)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button callbacks."""
    query = update.callback_query
    await query.answer()

    if query.data.startswith('select_student_'):
        return await student_selected(update, context)
    elif query.data == 'view_appointments':
        await view_appointments(update, context)
    elif query.data == 'book_appointment':
        return await book_appointment(update, context)
    elif query.data == 'cancel_appointment':
        return await cancel_appointment(update, context)
    elif query.data.startswith('select_doctor_'):
        return await select_doctor(update, context)
    elif query.data.startswith('time_'):
        return await select_time(update, context)
    elif query.data in ['confirm_booking', 'cancel_booking']:
        return await confirm_booking(update, context)
    elif query.data.startswith('cancel_app_'):
        return await confirm_cancellation(update, context)
    elif query.data in ['confirm_cancel', 'keep_appointment']:
        return await process_cancellation(update, context)
    elif query.data == 'view_records':
        await view_records(update, context)
    elif query.data == 'view_immunization':
        await view_immunization(update, context)
    elif query.data.startswith('check_in_'):
        await check_in(update, context)

async def view_appointments(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View student's appointments."""
    student_id = context.user_data.get('student_id')
    if not student_id:
        await update.callback_query.message.reply_text(
            "Please start the bot with /start to select your student ID first."
        )
        return
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
    SELECT DISTINCT a.appointment_id, a.appointment_date, a.appointment_time, a.status, a.reason,
           ms.first_name as doctor_first, ms.last_name as doctor_last,
           at.tracking_id, at.check_in_time, at.check_out_time, at.status as tracking_status
    FROM appointments a
    JOIN medical_staff ms ON a.staff_id = ms.staff_id
    LEFT JOIN appointment_tracking at ON a.appointment_id = at.appointment_id
    WHERE a.student_id = %s
    ORDER BY a.appointment_date, a.appointment_time
    """
    
    cursor.execute(query, (student_id,))
    appointments = cursor.fetchall()
    
    if not appointments:
        await update.callback_query.message.reply_text("You have no appointments scheduled.")
    else:
        message = "Your Appointments:\n\n"
        for app in appointments:
            message += f"Date: {app['appointment_date']}\n"
            message += f"Time: {app['appointment_time']}\n"
            message += f"Doctor: Dr. {app['doctor_first']} {app['doctor_last']}\n"
            message += f"Reason: {app['reason']}\n"
            message += f"Status: {app['status'] or 'Scheduled'}\n"
            
            if app['check_in_time']:
                message += f"Checked in: {app['check_in_time']}\n"
            if app['check_out_time']:
                message += f"Checked out: {app['check_out_time']}\n"
            
            message += "\n"
        
        await update.callback_query.message.reply_text(message)
    
    cursor.close()
    conn.close()

async def check_in(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle appointment check-in."""
    query = update.callback_query
    await query.answer()
    
    appointment_id = query.data.split('_')[-1]
    student_id = context.user_data.get('student_id')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Update appointment tracking
        update_query = """
        UPDATE appointment_tracking 
        SET check_in_time = NOW(), 
            status = 'Checked In'
        WHERE appointment_id = %s AND student_id = %s
        """
        cursor.execute(update_query, (appointment_id, student_id))
        conn.commit()
        
        await query.edit_message_text("You have been checked in successfully!")
    except Exception as e:
        logger.error(f"Error during check-in: {str(e)}")
        await query.edit_message_text("Sorry, there was an error during check-in. Please try again.")
    finally:
        cursor.close()
        conn.close()

async def book_appointment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start the appointment booking process."""
    student_id = context.user_data.get('student_id')
    if not student_id:
        await update.callback_query.message.reply_text(
            "Please start the bot with /start to select your student ID first."
        )
        return
    
    # Get available doctors
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT staff_id, first_name, last_name, specialization FROM medical_staff")
    doctors = cursor.fetchall()
    cursor.close()
    conn.close()
    
    # Create keyboard with doctor options
    keyboard = []
    for doctor in doctors:
        keyboard.append([InlineKeyboardButton(
            f"Dr. {doctor['first_name']} {doctor['last_name']} - {doctor['specialization']}",
            callback_data=f"select_doctor_{doctor['staff_id']}"
        )])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.reply_text(
        "Please select a doctor:",
        reply_markup=reply_markup
    )
    return BOOKING_DATE

async def select_doctor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle doctor selection."""
    query = update.callback_query
    await query.answer()
    
    staff_id = query.data.split('_')[-1]
    context.user_data['booking_staff_id'] = staff_id
    
    # Get doctor's name for confirmation
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT first_name, last_name FROM medical_staff WHERE staff_id = %s", (staff_id,))
    doctor = cursor.fetchone()
    cursor.close()
    conn.close()
    
    await query.edit_message_text(
        f"You selected Dr. {doctor['first_name']} {doctor['last_name']}\n"
        "Please enter the date for your appointment (YYYY-MM-DD):"
    )
    return BOOKING_TIME

async def select_date(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle date selection."""
    try:
        date = datetime.strptime(update.message.text, '%Y-%m-%d').date()
        today = datetime.now().date()
        
        if date < today:
            await update.message.reply_text("Please select a future date.")
            return BOOKING_TIME
        context.user_data['booking_date'] = date
        
        # Get doctor's name for confirmation
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT first_name, last_name, specialization FROM medical_staff WHERE staff_id = %s", 
                      (context.user_data['booking_staff_id'],))
        doctor = cursor.fetchone()
        cursor.close()
        conn.close()
        
        keyboard = [
            [InlineKeyboardButton("Confirm", callback_data="confirm_booking")],
            [InlineKeyboardButton("Cancel", callback_data="cancel_booking")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        confirmation_message = (
            f"Please confirm your appointment:\n\n"
            f"👨‍⚕️ Doctor: Dr. {doctor['first_name']} {doctor['last_name']}\n"
            f"   Specialization: {doctor['specialization']}\n"
            f"📅 Date: {date.strftime('%B %d, %Y')}\n"
            f"⏰ Time: 9:00 AM - 4:00 PM\n"
            f"📝 Reason: General Checkup\n\n"
            f"Please confirm or cancel this appointment:"
        )
        
        await update.message.reply_text(confirmation_message, reply_markup=reply_markup)
        return BOOKING_CONFIRM
    except ValueError:
        await update.message.reply_text("Invalid date format. Please use YYYY-MM-DD.")
        return BOOKING_TIME

async def confirm_booking(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle booking confirmation."""
    query = update.callback_query
    await query.answer()
    
    if query.data == "confirm_booking":
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Insert appointment
            insert_query = """
            INSERT INTO appointments (student_id, staff_id, appointment_date, appointment_time, reason, status)
            VALUES (%s, %s, %s, %s, %s, 'Scheduled')
            """
            cursor.execute(insert_query, (
                context.user_data['student_id'],
                context.user_data['booking_staff_id'],
                context.user_data['booking_date'],
                '09:00:00',  # Default time
                'General Checkup'  # Default reason
            ))
            conn.commit()
            
            await query.edit_message_text("Appointment booked successfully!")
        except Exception as e:
            logger.error(f"Error booking appointment: {str(e)}")
            await query.edit_message_text("Sorry, there was an error booking your appointment. Please try again.")
        finally:
            cursor.close()
            conn.close()
    else:
        await query.edit_message_text("Appointment booking cancelled.")
    
    # Clear booking data
    for key in ['booking_staff_id', 'booking_date']:
        if key in context.user_data:
            del context.user_data[key]
    
    return ConversationHandler.END

async def cancel_appointment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start appointment cancellation process."""
    student_id = context.user_data.get('student_id')
    if not student_id:
        await update.callback_query.message.reply_text(
            "Please start the bot with /start to select your student ID first."
        )
        return
    
    # Get upcoming appointments
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT a.appointment_id, a.appointment_date, a.appointment_time, a.reason, a.status,
           ms.first_name as doctor_first, ms.last_name as doctor_last
    FROM appointments a
    JOIN medical_staff ms ON a.staff_id = ms.staff_id
    WHERE a.student_id = %s 
    AND a.appointment_date >= CURDATE()
    ORDER BY a.appointment_date, a.appointment_time
    """
    cursor.execute(query, (student_id,))
    appointments = cursor.fetchall()
    cursor.close()
    conn.close()
    
    if not appointments:
        await update.callback_query.message.reply_text("You have no upcoming appointments to cancel.")
        return
    
    # Create keyboard with appointment options
    keyboard = []
    for app in appointments:
        status_text = f" ({app['status']})" if app['status'] else ""
        keyboard.append([InlineKeyboardButton(
            f"{app['appointment_date']} {app['appointment_time']} - Dr. {app['doctor_first']} {app['doctor_last']}{status_text}",
            callback_data=f"cancel_app_{app['appointment_id']}"
        )])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.reply_text(
        "Select the appointment you want to cancel:",
        reply_markup=reply_markup
    )
    return CANCEL_CONFIRM

async def confirm_cancellation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle appointment cancellation confirmation."""
    query = update.callback_query
    await query.answer()
    
    appointment_id = query.data.split('_')[-1]
    context.user_data['cancel_appointment_id'] = appointment_id
    
    keyboard = [
        [InlineKeyboardButton("Yes, cancel appointment", callback_data="confirm_cancel")],
        [InlineKeyboardButton("No, keep appointment", callback_data="keep_appointment")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        "Are you sure you want to cancel this appointment?",
        reply_markup=reply_markup
    )
    return CANCEL_CONFIRM

async def process_cancellation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Process the appointment cancellation."""
    query = update.callback_query
    await query.answer()
    
    if query.data == "confirm_cancel":
        appointment_id = context.user_data.get('cancel_appointment_id')
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Update appointment status
            update_query = """
            UPDATE appointments 
            SET status = 'Cancelled'
            WHERE appointment_id = %s AND student_id = %s
            """
            cursor.execute(update_query, (appointment_id, context.user_data['student_id']))
            conn.commit()
            
            # Update tracking status
            update_tracking = """
            UPDATE appointment_tracking 
            SET status = 'Cancelled'
            WHERE appointment_id = %s
            """
            cursor.execute(update_tracking, (appointment_id,))
            conn.commit()
            
            await query.edit_message_text("Appointment cancelled successfully.")
        except Exception as e:
            logger.error(f"Error cancelling appointment: {str(e)}")
            await query.edit_message_text("Sorry, there was an error cancelling your appointment. Please try again.")
        finally:
            cursor.close()
            conn.close()
    else:
        await query.edit_message_text("Appointment cancellation cancelled.")
    
    # Clear cancellation data
    if 'cancel_appointment_id' in context.user_data:
        del context.user_data['cancel_appointment_id']
    
    return ConversationHandler.END

async def view_records(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View student's health records."""
    student_id = context.user_data.get('student_id')
    if not student_id:
        await update.callback_query.message.reply_text(
            "Please start the bot with /start to select your student ID first."
        )
        return
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
    SELECT visit_date, diagnosis, treatment, prescription
    FROM health_records
    WHERE student_id = %s
    ORDER BY visit_date DESC
    """
    
    cursor.execute(query, (student_id,))
    records = cursor.fetchall()
    
    if not records:
        await update.callback_query.message.reply_text("No health records found.")
    else:
        message = "Your Health Records:\n\n"
        for record in records:
            message += f"Date: {record['visit_date']}\n"
            message += f"Diagnosis: {record['diagnosis']}\n"
            message += f"Treatment: {record['treatment']}\n"
            message += f"Prescription: {record['prescription']}\n\n"
        
        await update.callback_query.message.reply_text(message)
    
    cursor.close()
    conn.close()

async def view_immunization(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View student's immunization records."""
    student_id = context.user_data.get('student_id')
    if not student_id:
        await update.callback_query.message.reply_text(
            "Please start the bot with /start to select your student ID first."
        )
        return
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
    SELECT vaccine_name, date_administered, next_due_date, status
    FROM immunization_records
    WHERE student_id = %s
    ORDER BY date_administered DESC
    """
    
    cursor.execute(query, (student_id,))
    immunizations = cursor.fetchall()
    
    if not immunizations:
        await update.callback_query.message.reply_text("No immunization records found.")
    else:
        message = "Your Immunization Records:\n\n"
        for imm in immunizations:
            message += f"Vaccine: {imm['vaccine_name']}\n"
            message += f"Date Administered: {imm['date_administered']}\n"
            message += f"Next Due Date: {imm['next_due_date']}\n"
            message += f"Status: {imm['status']}\n\n"
        
        await update.callback_query.message.reply_text(message)
    
    cursor.close()
    conn.close()

def main():
    """Start the bot."""
    try:
        logger.info("Starting bot...")
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        logger.debug(f"Token read from .env: {token}")
        
        if not token:
            logger.error("TELEGRAM_BOT_TOKEN not found in environment variables")
            return
        
        if "your_bot_token_here" in token:
            logger.error("Bot token not properly set in .env file")
            return
            
        logger.info("Initializing bot with token")
        application = Application.builder().token(token).build()

        # Add conversation handler for student selection
        conv_handler = ConversationHandler(
            entry_points=[CommandHandler('start', start)],
            states={
                STUDENT_ID: [CallbackQueryHandler(student_selected, pattern='^select_student_')]
            },
            fallbacks=[]
        )
        application.add_handler(conv_handler)

        # Add booking conversation handler
        booking_handler = ConversationHandler(
            entry_points=[CallbackQueryHandler(book_appointment, pattern='^book_appointment$')],
            states={
                BOOKING_DATE: [CallbackQueryHandler(select_doctor, pattern='^select_doctor_')],
                BOOKING_TIME: [MessageHandler(filters.TEXT & ~filters.COMMAND, select_date)],
                BOOKING_CONFIRM: [CallbackQueryHandler(confirm_booking, pattern='^(confirm|cancel)_booking$')]
            },
            fallbacks=[]
        )
        application.add_handler(booking_handler)

        # Add cancellation conversation handler
        cancel_handler = ConversationHandler(
            entry_points=[CallbackQueryHandler(cancel_appointment, pattern='^cancel_appointment$')],
            states={
                CANCEL_CONFIRM: [CallbackQueryHandler(confirm_cancellation, pattern='^cancel_app_'),
                               CallbackQueryHandler(process_cancellation, pattern='^(confirm_cancel|keep_appointment)$')]
            },
            fallbacks=[]
        )
        application.add_handler(cancel_handler)

        # Add other handlers
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CallbackQueryHandler(button_handler))

        logger.info("Starting bot polling...")
        application.run_polling()
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        logger.error("Please check your .env file and make sure the token is correct")

if __name__ == '__main__':
    main() 