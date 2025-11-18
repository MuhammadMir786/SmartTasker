# SmartTasker: Productivity Web App  
#### Video Demo: https://youtu.be/NwZ3BmN0Flc  
#### Description

**SmartTasker** is a personal productivity web application designed to help users organize tasks efficiently and stay focused throughout the day. Built as the final project for **Harvard CS50**, it features a clean UI, secure user authentication, and intuitive task management tools.

This project reflects my interest in building practical, real-world software — something simple, responsive, and genuinely useful for daily productivity.

---

## 🔧 Core Features

- **User Authentication**  
  Users can register, log in, and manage their own task lists. Sessions ensure complete data isolation per user.

- **Add Tasks**  
  Create tasks with a title, optional due date, and priority level.

- **Inline Task Editing**  
  Update task titles directly on the page without reloading.

- **Mark Complete / Incomplete**  
  Toggle task state with a checkbox.

- **Pinned Tasks**  
  Important tasks can be pinned to stay at the top.

- **Priority Labels**  
  Tasks are visually marked as Low, Medium, or High priority.

- **Due Date Labels**  
  Automatically shows:
  - **Due Today**
  - **Overdue**
  - **Upcoming**

- **Progress Bar**  
  A dynamic progress bar updates in real time as tasks are completed.

- **Responsive Design**  
  Built with Bootstrap 5 for seamless use across desktop and mobile.

---

## 📁 File Structure

- **`app.py`**  
  Main Flask application containing route handlers, authentication logic, session management, and task CRUD operations.

- **`helpers.py`**  
  Utility functions including decorators such as `login_required`.

- **`init_db.py`**  
  Script for initializing the SQLite database with the required tables.

- **`templates/`**  
  HTML templates rendered with Jinja2:
  - `layout.html` — Base layout  
  - `index.html` — Home page  
  - `register.html` — Registration form  
  - `login.html` — Login form  
  - `tasks.html` — Main dashboard  

- **`static/`**  
  - `styles.css` — Custom styling for UI components and task visuals  

- **`database.db`**  
  SQLite database storing users and tasks.

- **`requirements.txt`**  
  Python dependencies for running the project.

- **`README.md`**  
  Project documentation (this file).

---

## 🧠 Design Decisions

- **Data Isolation:**  
  Every task is linked to a specific `user_id`, ensuring privacy and multi-user support.

- **Inline Editing:**  
  Tasks can be edited directly in place for a smoother UX, reducing clicks and page reloads.

- **Simple and Minimalist UI:**  
  Built with Bootstrap for clarity and accessibility.

- **Modularity:**  
  Logic is separated into routes, helpers, templates, and static files to maintain clean structure and scalability.

---

## 🚧 Challenges Faced

1. **Inline Editing Logic**  
   Making edits seamless required mixing Flask routes with JavaScript event handling.

2. **Task State Calculations**  
   Automating "Overdue" and "Due Today" states required careful comparison of date values.

3. **Progress Bar Sync**  
   Ensuring real-time updates without page reloads required DOM manipulation and clean structuring of the task objects.

---

## 🚀 Future Enhancements

After CS50 submission, I plan to extend SmartTasker with:

- **AI Assistant Integration**  
  GPT-powered task suggestions, auto-categorization, and productivity coaching.

- **Pomodoro Timer**  
  Built-in focus sessions.

- **Habit Tracking & Streaks**  
  Gamifying consistency.

- **Calendar View**  
  Weekly/monthly task planning.

- **Analytics Dashboard**  
  Charts showing productivity trends.

- **Dark Mode**  
  User-toggleable theme.

---

## 📝 Conclusion

SmartTasker is more than a to-do list — it is a practical productivity companion intended to help users manage their time with clarity and focus. This project demonstrates my capabilities in:

- Backend development with Flask  
- Frontend design with HTML/CSS/Bootstrap  
- Database design with SQLite  
- Full-stack application structure  
- Clean, user-centered product design  

I built this project to be simple, functional, and extensible — and I plan to continue improving it beyond the CS50 scope.

