CREATE DATABASE IF NOT EXISTS smart_campus_db
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE smart_campus_db;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(190) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('admin','faculty','student') NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS departments (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL UNIQUE,
  code VARCHAR(20) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL UNIQUE,
  register_no VARCHAR(40) NOT NULL UNIQUE,
  department_id INT,
  semester TINYINT NOT NULL DEFAULT 1,
  batch_year SMALLINT,
  phone VARCHAR(25),
  date_of_birth DATE,
  placement_eligible BOOLEAN NOT NULL DEFAULT TRUE,
  CONSTRAINT fk_student_user FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_student_department FOREIGN KEY(department_id) REFERENCES departments(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS faculty (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL UNIQUE,
  employee_no VARCHAR(40) NOT NULL UNIQUE,
  department_id INT,
  designation VARCHAR(100),
  phone VARCHAR(25),
  CONSTRAINT fk_faculty_user FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_faculty_department FOREIGN KEY(department_id) REFERENCES departments(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS courses (
  id INT AUTO_INCREMENT PRIMARY KEY,
  course_code VARCHAR(30) NOT NULL UNIQUE,
  course_name VARCHAR(150) NOT NULL,
  department_id INT,
  semester TINYINT NOT NULL,
  credits TINYINT NOT NULL DEFAULT 3,
  faculty_id INT,
  CONSTRAINT fk_course_department FOREIGN KEY(department_id) REFERENCES departments(id) ON DELETE SET NULL,
  CONSTRAINT fk_course_faculty FOREIGN KEY(faculty_id) REFERENCES faculty(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS enrollments (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  course_id INT NOT NULL,
  academic_year VARCHAR(20) NOT NULL,
  UNIQUE KEY uq_enrollment(student_id,course_id,academic_year),
  CONSTRAINT fk_enrollment_student FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE,
  CONSTRAINT fk_enrollment_course FOREIGN KEY(course_id) REFERENCES courses(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS attendance (
  id INT AUTO_INCREMENT PRIMARY KEY,
  enrollment_id INT NOT NULL,
  attendance_date DATE NOT NULL,
  status ENUM('Present','Absent','On Duty') NOT NULL,
  marked_by INT,
  UNIQUE KEY uq_attendance(enrollment_id,attendance_date),
  CONSTRAINT fk_attendance_enrollment FOREIGN KEY(enrollment_id) REFERENCES enrollments(id) ON DELETE CASCADE,
  CONSTRAINT fk_attendance_faculty FOREIGN KEY(marked_by) REFERENCES faculty(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS marks (
  id INT AUTO_INCREMENT PRIMARY KEY,
  enrollment_id INT NOT NULL,
  assessment VARCHAR(80) NOT NULL,
  max_marks DECIMAL(7,2) NOT NULL,
  marks_obtained DECIMAL(7,2) NOT NULL,
  entered_by INT,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  UNIQUE KEY uq_marks(enrollment_id,assessment),
  CONSTRAINT fk_marks_enrollment FOREIGN KEY(enrollment_id) REFERENCES enrollments(id) ON DELETE CASCADE,
  CONSTRAINT fk_marks_faculty FOREIGN KEY(entered_by) REFERENCES faculty(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS fees (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  fee_type VARCHAR(100) NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  due_date DATE,
  paid_amount DECIMAL(10,2) NOT NULL DEFAULT 0,
  paid_on DATE,
  CONSTRAINT fk_fee_student FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS placements (
  id INT AUTO_INCREMENT PRIMARY KEY,
  company_name VARCHAR(150) NOT NULL,
  role_title VARCHAR(150) NOT NULL,
  description TEXT,
  minimum_cgpa DECIMAL(3,2) NOT NULL DEFAULT 0,
  eligible_departments TEXT,
  application_deadline DATE,
  package_lpa DECIMAL(8,2),
  is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS placement_applications (
  id INT AUTO_INCREMENT PRIMARY KEY,
  placement_id INT NOT NULL,
  student_id INT NOT NULL,
  status ENUM('Applied','Shortlisted','Selected','Rejected') NOT NULL DEFAULT 'Applied',
  applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uq_placement_application(placement_id,student_id),
  CONSTRAINT fk_application_placement FOREIGN KEY(placement_id) REFERENCES placements(id) ON DELETE CASCADE,
  CONSTRAINT fk_application_student FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
);

INSERT IGNORE INTO departments(name,code) VALUES
('Computer Science and Engineering','CSE'),
('Information Science and Engineering','ISE'),
('Electronics and Communication Engineering','ECE'),
('Mechanical Engineering','ME');
