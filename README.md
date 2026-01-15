# Student Course Registration System (SCRS)

## Student Information
- Name: Oluleye Oluwatunmise Emmanuel
- Matric Number: 24/14057
- Course: Software Engineering (SEN 201)
- Department: Computer Science
- Institution: Caleb University

---

## 1. Introduction
This project demonstrates the application of the Software Development Life Cycle (SDLC) in building a **Student Course Registration System**. The system allows students to register and view courses using a simple console interface.

---

## 2. Project Description
The **Student Course Registration System (SCRS)** is a console-based Python application that enables students to:
- Enter personal details (name and matric number)
- Register courses
- View registered courses

---

## 3. Software Development Life Cycle (SDLC)

### 3.1 Requirement Analysis
**Functional Requirements**
- Input student name and matric number
- Register courses
- View registered courses

**Non-Functional Requirements**
- User-friendly interface
- Fast execution
- Platform independent

### 3.2 System Design
- Object-Oriented Programming (OOP) design
- Components:
  - `Student` class
  - `Course` class
  - Main program module

**Design & Implementation Nomenclature**

| Design Component | Implementation Name |
|------------------|-------------------|
| Student           | `Student`          |
| Course            | `Course`           |
| Register Course   | `register_course()`|
| View Courses      | `view_courses()`   |

### 3.3 Implementation
- Implemented in **Python**
- Menu-driven console interface
- Lists used for storing data

### 3.4 Testing
| Test Case | Description | Expected Outcome |
|-----------|------------|-----------------|
| Register Course | Enter course details | Course successfully registered |
| View Courses    | Select view option | Shows registered courses |
| Exit System     | Choose exit | Program terminates |

### 3.5 Deployment
Run the program on any system with Python installed:

```bash
python student_course_registration.py
