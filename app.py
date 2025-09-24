import streamlit as st


if "students" not in st.session_state:
    st.session_state.students = {}
    st.session_state.student_id = 1


def create_student(name, age, course):
    st.session_state.students[st.session_state.student_id] = {
        "name": name,
        "age": age,
        "course": course,
    }
    st.session_state.student_id += 1

def read_students():
    return st.session_state.students

def update_student(student_id, name, age, course):
    if student_id in st.session_state.students:
        st.session_state.students[student_id] = {
            "name": name,
            "age": age,
            "course": course,
        }

def delete_student(student_id):
    if student_id in st.session_state.students:
        del st.session_state.students[student_id]


st.set_page_config(page_title="Student Management System", layout="centered")
st.title("Student Management System")

menu = ["Create", "Read", "Update", "Delete"]
choice = st.sidebar.radio("Menu", menu)

# CREATE
if choice == "Create":
    st.header("Create Student")
    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1, max_value=100)
    course = st.text_input("Enter Course")
    if st.button("Add Student"):
        if name and course:
            create_student(name, age, course)
            st.success(f"Student '{name}' added successfully!")
        else:
            st.error("Please fill all fields!")

# READ
elif choice == "Read":
    st.header("Read Students")
    students = read_students()
    if students:
        st.table([(sid, data["name"], data["age"], data["course"]) for sid, data in students.items()])
    else:
        st.info("No students available.")

# UPDATE
elif choice == "Update":
    st.header("Update Student")
    students = read_students()
    if students:
        sid = st.selectbox("Select Student ID", list(students.keys()))
        student = students[sid]

        new_name = st.text_input("Name", student["name"])
        new_age = st.number_input("Age", min_value=1, max_value=100, value=student["age"])
        new_course = st.text_input("Course", student["course"])

        if st.button("Update"):
            update_student(sid, new_name, new_age, new_course)
            st.success(f"Student '{new_name}' updated successfully!")
    else:
        st.info("No students to update.")

# DELETE
elif choice == "Delete":
    st.header("Delete Student")
    students = read_students()
    if students:
        sid = st.selectbox("Select Student ID", list(students.keys()))
        if st.button("Delete"):
            name = students[sid]["name"]
            delete_student(sid)
            st.success(f"Student '{name}' deleted successfully!")
    else:
        st.info("No students to delete.")







