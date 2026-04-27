import streamlit as st
import datetime
from db import init_db
import services
import utils

# Set page config
st.set_page_config(page_title="SMART ANGANA", layout="wide")

# Initialize database
init_db()

def main():
    st.sidebar.title("Smart Angana")
    st.sidebar.subheader("Navigation")
    
    menu = ["Home", "Register Child", "Growth Entry", "Attendance", "Dashboard"]
    choice = st.sidebar.radio("Go to", menu)
    
    if choice == "Home":
        show_home()
    elif choice == "Register Child":
        show_register_child()
    elif choice == "Growth Entry":
        show_growth_entry()
    elif choice == "Attendance":
        show_attendance()
    elif choice == "Dashboard":
        show_dashboard()

def show_home():
    st.title("Welcome to SMART ANGANA 🌟")
    st.markdown("""
    ### Intelligent Growth & Attendance Monitoring System
    
    Use the sidebar to navigate through the modules:
    - **Register Child**: Enroll a new child into the system.
    - **Growth Entry**: Record height, weight, and calculate BMI.
    - **Attendance**: Mark daily attendance for children.
    - **Dashboard**: View all registered data, growth records, and attendance logs.
    """)

def show_register_child():
    st.title("👶 Register Child")
    
    with st.form("register_form"):
        name = st.text_input("Full Name*")
        dob = st.date_input("Date of Birth*", min_value=datetime.date(2010, 1, 1), max_value=datetime.date.today())
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        parent_phone = st.text_input("Parent Phone Number*")
        
        submit = st.form_submit_button("Register")
        
        if submit:
            if not name.strip():
                st.error("Name is required.")
            elif not parent_phone.strip() or not utils.validate_phone(parent_phone):
                st.error("Please enter a valid phone number (10-15 digits).")
            else:
                try:
                    success = services.register_child(name.strip(), str(dob), gender, parent_phone.strip())
                    if success:
                        st.success(f"Child '{name}' registered successfully!")
                    else:
                        st.error("Registration failed. A child with the same name and DOB already exists.")
                except Exception as e:
                    st.error(f"Database error: {e}")

def show_growth_entry():
    st.title("📈 Growth Monitoring")
    
    children = services.get_children_dict()
    
    if not children:
        st.warning("No children registered yet. Please register a child first.")
        return
        
    # Create dropdown options
    child_options = {f"{c['name']} (DOB: {c['dob']})": c['id'] for c in children}
    
    with st.form("growth_form"):
        selected_child = st.selectbox("Select Child*", list(child_options.keys()))
        height = st.number_input("Height (cm)*", min_value=10.0, max_value=200.0, step=0.1)
        weight = st.number_input("Weight (kg)*", min_value=1.0, max_value=100.0, step=0.1)
        record_date = st.date_input("Date*", value=datetime.date.today(), max_value=datetime.date.today())
        
        submit = st.form_submit_button("Calculate & Save")
        
        if submit:
            try:
                child_id = child_options[selected_child]
                bmi = utils.calculate_bmi(weight, height)
                category = utils.get_bmi_category(bmi)
                
                st.info(f"**Calculated BMI:** {bmi} ({category})")
                
                success = services.add_growth_record(child_id, height, weight, bmi, str(record_date))
                
                if success:
                    st.success("Growth record saved successfully!")
                else:
                    st.error("Failed to save growth record.")
            except Exception as e:
                st.error(f"Error: {e}")

def show_attendance():
    st.title("📅 Mark Attendance")
    
    children_df = services.get_all_children()
    
    if children_df.empty:
        st.warning("No children registered yet. Please register a child first.")
        return
        
    attendance_date = st.date_input("Attendance Date", value=datetime.date.today(), max_value=datetime.date.today())
    
    st.write(f"Marking attendance for: **{attendance_date}**")
    
    with st.form("attendance_form"):
        attendance_status = {}
        for _, row in children_df.iterrows():
            # Default to present (True)
            attendance_status[row['id']] = st.checkbox(f"{row['name']} (DOB: {row['dob']})", value=True)
            
        submit = st.form_submit_button("Submit Attendance")
        
        if submit:
            records = []
            for child_id, is_present in attendance_status.items():
                status = "Present" if is_present else "Absent"
                records.append((child_id, str(attendance_date), status))
                
            try:
                success = services.mark_attendance(records)
                if success:
                    st.success("Attendance marked successfully!")
                else:
                    st.error("Failed to mark attendance.")
            except Exception as e:
                st.error(f"Error: {e}")

def show_dashboard():
    st.title("📊 Data Dashboard")
    
    tab1, tab2, tab3 = st.tabs(["Children Directory", "Growth Records", "Attendance Logs"])
    
    with tab1:
        st.subheader("Registered Children")
        children_df = services.get_all_children()
        if children_df.empty:
            st.info("No records found.")
        else:
            st.dataframe(children_df, use_container_width=True, hide_index=True)
            
    with tab2:
        st.subheader("Growth Records")
        growth_df = services.get_all_growth_records()
        if growth_df.empty:
            st.info("No records found.")
        else:
            # Add category column for display
            growth_df['category'] = growth_df['bmi'].apply(utils.get_bmi_category)
            st.dataframe(growth_df, use_container_width=True, hide_index=True)
            
    with tab3:
        st.subheader("Attendance Logs")
        attendance_df = services.get_attendance_records()
        if attendance_df.empty:
            st.info("No records found.")
        else:
            st.dataframe(attendance_df, use_container_width=True, hide_index=True)

if __name__ == "__main__":
    main()
