import streamlit as st
import pandas as pd
from db import query,execute
from auth import login,logout,hash_password
from ui import apply_theme, page_header

st.set_page_config(page_title="Smart Campus | Campus Portal",page_icon="🎓",layout="wide",initial_sidebar_state="expanded")
apply_theme()
page_header()

def safe_query(sql,params=(),fetch="all"):
    try: return query(sql,params,fetch)
    except Exception as e:
        st.error(f"Database error: {e}")
        return [] if fetch=="all" else None

def login_screen():
    a,b=st.columns(2)
    with a:
        st.subheader("Login")
        with st.form("login"):
            email=st.text_input("Email")
            password=st.text_input("Password",type="password")
            submitted=st.form_submit_button("Sign in",use_container_width=True)
        if submitted:
            try:
                if login(email,password): st.rerun()
                else: st.error("Invalid credentials or inactive account.")
            except Exception as e: st.error(f"Could not sign in: {e}")
    with b:
        st.subheader("Student registration")
        with st.form("register"):
            name=st.text_input("Full name")
            reg=st.text_input("Register number")
            remail=st.text_input("College email")
            phone=st.text_input("Phone (optional)")
            pw=st.text_input("Create password",type="password")
            confirm=st.text_input("Confirm password",type="password")
            ok=st.form_submit_button("Register as student",use_container_width=True)
        if ok:
            if not all([name.strip(),reg.strip(),remail.strip(),pw]): st.warning("Complete all required fields.")
            elif pw!=confirm: st.error("Passwords do not match.")
            elif len(pw)<8: st.error("Use at least 8 characters for the password.")
            else:
                try:
                    uid=query("INSERT INTO users(full_name,email,password_hash,role) VALUES(%s,%s,%s,'student')",(name.strip(),remail.strip().lower(),hash_password(pw)),"last")
                    query("INSERT INTO students(user_id,register_no,phone) VALUES(%s,%s,%s)",(uid,reg.strip(),phone.strip() or None),"none")
                    st.success("Registration successful. You can now sign in.")
                except Exception as e: st.error(f"Registration failed. Check whether the email or register number is already used. Details: {e}")

def admin_portal(user):
    st.header("Administrator dashboard")
    tabs=st.tabs(["Overview","Students","Faculty","Departments & courses","Enrollments","Subject marks","Placements"])
    with tabs[0]:
        c1,c2,c3,c4=st.columns(4)
        for col,label,sql in [(c1,"Students","SELECT COUNT(*) n FROM students"),(c2,"Faculty","SELECT COUNT(*) n FROM faculty"),(c3,"Courses","SELECT COUNT(*) n FROM courses"),(c4,"Placement drives","SELECT COUNT(*) n FROM placements WHERE is_active=1")]:
            r=safe_query(sql,fetch="one"); col.metric(label,(r or {}).get("n",0))
    with tabs[1]:
        st.subheader("Add student account")
        with st.form("add_student"):
            n=st.text_input("Student full name"); em=st.text_input("Student email"); rn=st.text_input("Register number"); sem=st.number_input("Semester",1,12,1); dep=safe_query("SELECT id,name FROM departments")
            depmap={d["name"]:d["id"] for d in dep}; dname=st.selectbox("Department",list(depmap) or ["No departments"])
            p=st.text_input("Temporary password",type="password"); go=st.form_submit_button("Create student")
        if go:
            try:
                if not all([n,em,rn,p]) or not depmap: st.error("Fill all fields and create a department first.")
                else:
                    uid=query("INSERT INTO users(full_name,email,password_hash,role) VALUES(%s,%s,%s,'student')",(n,em.lower(),hash_password(p)),"last")
                    query("INSERT INTO students(user_id,register_no,semester,department_id) VALUES(%s,%s,%s,%s)",(uid,rn,sem,depmap[dname]),"none")
                    st.success("Student account created.")
            except Exception as e: st.error(str(e))
        rows=safe_query("SELECT s.register_no,u.full_name,u.email,d.name department,s.semester FROM students s JOIN users u ON u.id=s.user_id LEFT JOIN departments d ON d.id=s.department_id")
        st.dataframe(pd.DataFrame(rows),use_container_width=True,hide_index=True)
    with tabs[2]:
        st.subheader("Create faculty account")
        with st.form("add_faculty"):
            n=st.text_input("Faculty name"); em=st.text_input("Faculty email"); eno=st.text_input("Employee number"); title=st.text_input("Designation"); p=st.text_input("Initial password",type="password")
            deps=safe_query("SELECT id,name FROM departments"); dm={x["name"]:x["id"] for x in deps}; dn=st.selectbox("Faculty department",list(dm) or ["No departments"])
            go=st.form_submit_button("Create faculty")
        if go:
            try:
                if not all([n,em,eno,p]) or not dm: st.error("Complete fields and create a department.")
                else:
                    uid=query("INSERT INTO users(full_name,email,password_hash,role) VALUES(%s,%s,%s,'faculty')",(n,em.lower(),hash_password(p)),"last")
                    query("INSERT INTO faculty(user_id,employee_no,department_id,designation) VALUES(%s,%s,%s,%s)",(uid,eno,dm[dn],title),"none")
                    st.success("Faculty account created.")
            except Exception as e: st.error(str(e))
        rows=safe_query("SELECT f.employee_no,u.full_name,u.email,d.name department,f.designation FROM faculty f JOIN users u ON u.id=f.user_id LEFT JOIN departments d ON d.id=f.department_id")
        st.dataframe(pd.DataFrame(rows),use_container_width=True)
    with tabs[3]:
        with st.form("department"):
            dn=st.text_input("Department name"); dc=st.text_input("Department code"); add=st.form_submit_button("Add department")
        if add:
            try: execute("INSERT INTO departments(name,code) VALUES(%s,%s)",(dn,dc.upper())); st.success("Department added.")
            except Exception as e: st.error(str(e))
        st.divider(); st.subheader("Create course and assign faculty")
        depts=safe_query("SELECT id,name FROM departments"); dmap={x["name"]:x["id"] for x in depts}
        facs=safe_query("SELECT f.id,u.full_name FROM faculty f JOIN users u ON u.id=f.user_id"); fmap={x["full_name"]:x["id"] for x in facs}
        with st.form("course"):
            code=st.text_input("Course code"); cname=st.text_input("Course name"); sem=st.number_input("Course semester",1,12,1)
            dept=st.selectbox("Course department",list(dmap) or ["None"]); faculty=st.selectbox("Assigned faculty",["Unassigned"]+list(fmap))
            addc=st.form_submit_button("Create course")
        if addc:
            try:
                if not dmap: st.error("Add a department first.")
                else: execute("INSERT INTO courses(course_code,course_name,department_id,semester,faculty_id) VALUES(%s,%s,%s,%s,%s)",(code,cname,dmap[dept],sem,fmap.get(faculty))); st.success("Course created and faculty assigned.")
            except Exception as e: st.error(str(e))
        st.dataframe(pd.DataFrame(safe_query("SELECT c.course_code,c.course_name,c.semester,d.name department,u.full_name faculty FROM courses c LEFT JOIN departments d ON d.id=c.department_id LEFT JOIN faculty f ON f.id=c.faculty_id LEFT JOIN users u ON u.id=f.user_id")),use_container_width=True)
    with tabs[4]:
        students=safe_query("SELECT s.id,u.full_name,s.register_no FROM students s JOIN users u ON u.id=s.user_id")
        courses=safe_query("SELECT id,course_code,course_name FROM courses")
        sm={f'{x["register_no"]} — {x["full_name"]}':x["id"] for x in students}; cm={f'{x["course_code"]} — {x["course_name"]}':x["id"] for x in courses}
        with st.form("enrol"):
            sn=st.selectbox("Student",list(sm) or ["No students"]); cn=st.selectbox("Course",list(cm) or ["No courses"]); year=st.text_input("Academic year", "2026-27")
            go=st.form_submit_button("Enroll student")
        if go:
            try:
                if sm and cm: execute("INSERT INTO enrollments(student_id,course_id,academic_year) VALUES(%s,%s,%s)",(sm[sn],cm[cn],year)); st.success("Enrollment saved.")
            except Exception as e: st.error(str(e))
        st.dataframe(pd.DataFrame(safe_query("SELECT u.full_name,s.register_no,c.course_code,c.course_name,e.academic_year FROM enrollments e JOIN students s ON s.id=e.student_id JOIN users u ON u.id=s.user_id JOIN courses c ON c.id=e.course_id")),use_container_width=True)
    with tabs[5]:
        st.subheader("Enter subject-wise marks")
        st.caption("Record or update assessment marks for an enrolled student. These results appear in the student's dashboard.")
        enrollments=safe_query("""
            SELECT e.id enrollment_id,s.id student_id,s.register_no,u.full_name,
                   c.course_code,c.course_name,e.academic_year
            FROM enrollments e
            JOIN students s ON s.id=e.student_id
            JOIN users u ON u.id=s.user_id
            JOIN courses c ON c.id=e.course_id
            ORDER BY u.full_name,c.course_code
        """)
        enrollment_labels={
            f'{x["register_no"]} · {x["full_name"]} — {x["course_code"]} {x["course_name"]} ({x["academic_year"]})':x["enrollment_id"]
            for x in enrollments
        }
        if enrollment_labels:
            with st.form("admin_subject_marks"):
                selected=st.selectbox("Student and subject",list(enrollment_labels))
                assessment=st.text_input("Assessment",placeholder="e.g. Internal Assessment 1")
                max_marks=st.number_input("Maximum marks",min_value=1.0,value=50.0,step=1.0)
                obtained=st.number_input("Marks obtained",min_value=0.0,max_value=float(max_marks),value=0.0,step=1.0)
                save_marks=st.form_submit_button("Save subject marks",use_container_width=True)
            if save_marks:
                if not assessment.strip():
                    st.warning("Enter an assessment name.")
                else:
                    try:
                        execute(
                            "INSERT INTO marks(enrollment_id,assessment,max_marks,marks_obtained) VALUES(%s,%s,%s,%s) ON DUPLICATE KEY UPDATE max_marks=VALUES(max_marks),marks_obtained=VALUES(marks_obtained)",
                            (enrollment_labels[selected],assessment.strip(),max_marks,obtained)
                        )
                        st.success("Marks saved. The student's subject-wise results are updated.")
                    except Exception as e:
                        st.error(f"Could not save marks: {e}")
        else:
            st.info("No student-course enrollments found. Create a course and enroll students first.")
        st.divider()
        st.subheader("Published subject marks")
        published=safe_query("""
            SELECT s.register_no,u.full_name,c.course_code,c.course_name,
                   m.assessment,m.marks_obtained,m.max_marks,
                   ROUND((m.marks_obtained/m.max_marks)*100,1) percentage
            FROM marks m
            JOIN enrollments e ON e.id=m.enrollment_id
            JOIN students s ON s.id=e.student_id
            JOIN users u ON u.id=s.user_id
            JOIN courses c ON c.id=e.course_id
            ORDER BY u.full_name,c.course_code,m.assessment
        """)
        if published:
            st.dataframe(pd.DataFrame(published),use_container_width=True,hide_index=True)
        else:
            st.caption("No subject marks have been entered yet.")
    with tabs[6]:
        st.subheader("Publish a placement drive")
        with st.form("placement"):
            company=st.text_input("Company")
            role=st.text_input("Job role")
            mincg=st.number_input("Minimum CGPA",0.0,10.0,6.0)
            pkg=st.number_input("Package (LPA)",0.0,200.0,0.0)
            deadline=st.date_input("Application deadline")
            desc=st.text_area("Description")
            go=st.form_submit_button("Publish placement drive",use_container_width=True)
        if go:
            if not company.strip() or not role.strip():
                st.error("Enter both the company name and job role.")
            else:
                try:
                    execute("INSERT INTO placements(company_name,role_title,description,minimum_cgpa,package_lpa,application_deadline) VALUES(%s,%s,%s,%s,%s,%s)",(company.strip(),role.strip(),desc,mincg,pkg or None,deadline))
                    st.success("Placement drive published successfully.")
                    st.rerun()
                except Exception as e:
                    st.error(f"Could not publish placement drive: {e}")
        st.divider()
        st.subheader("Published placement records")
        placement_rows=safe_query("SELECT id,company_name,role_title,minimum_cgpa,package_lpa,application_deadline,is_active FROM placements ORDER BY id DESC")
        if placement_rows:
            st.caption(f"{len(placement_rows)} placement record(s)")
            st.dataframe(pd.DataFrame(placement_rows),use_container_width=True,hide_index=True)
        else:
            st.info("No placement records found. Publish a placement drive using the form above.")

def faculty_portal(user):
    st.header("Faculty dashboard")
    f=safe_query("SELECT id,employee_no,designation FROM faculty WHERE user_id=%s",(user["id"],),"one")
    if not f: st.error("Your login is not linked to a faculty profile. Ask the administrator to create/link it."); return
    courses=safe_query("SELECT id,course_code,course_name,semester FROM courses WHERE faculty_id=%s",(f["id"],))
    st.metric("Assigned courses",len(courses))
    for c in courses:
        with st.expander(f'{c["course_code"]} — {c["course_name"]} (Semester {c["semester"]})'):
            students=safe_query("SELECT e.id enrollment_id,s.register_no,u.full_name FROM enrollments e JOIN students s ON s.id=e.student_id JOIN users u ON u.id=s.user_id WHERE e.course_id=%s",(c["id"],))
            st.dataframe(pd.DataFrame(students),use_container_width=True)
            if students:
                choices={f'{x["register_no"]} — {x["full_name"]}':x["enrollment_id"] for x in students}
                with st.form(f'att_{c["id"]}'):
                    who=st.selectbox("Student",list(choices),key=f"aw{c['id']}")
                    date=st.date_input("Attendance date",key=f"ad{c['id']}")
                    status=st.selectbox("Status",["Present","Absent","On Duty"],key=f"as{c['id']}")
                    save=st.form_submit_button("Save attendance")
                if save:
                    try: execute("INSERT INTO attendance(enrollment_id,attendance_date,status,marked_by) VALUES(%s,%s,%s,%s) ON DUPLICATE KEY UPDATE status=VALUES(status),marked_by=VALUES(marked_by)",(choices[who],date,status,f["id"])); st.success("Attendance saved.")
                    except Exception as e: st.error(str(e))
                with st.form(f"marks_{c['id']}"):
                    who2=st.selectbox("Student for marks",list(choices),key=f"mw{c['id']}")
                    assessment=st.text_input("Assessment name",key=f"mn{c['id']}")
                    maximum=st.number_input("Maximum marks",min_value=1.0,value=100.0,key=f"mx{c['id']}")
                    obtained=st.number_input("Marks obtained",min_value=0.0,max_value=float(maximum),value=0.0,key=f"mo{c['id']}")
                    save2=st.form_submit_button("Save marks")
                if save2:
                    try: execute("INSERT INTO marks(enrollment_id,assessment,max_marks,marks_obtained,entered_by) VALUES(%s,%s,%s,%s,%s) ON DUPLICATE KEY UPDATE max_marks=VALUES(max_marks),marks_obtained=VALUES(marks_obtained),entered_by=VALUES(entered_by)",(choices[who2],assessment,maximum,obtained,f["id"])); st.success("Marks saved.")
                    except Exception as e: st.error(str(e))

def student_portal(user):
    st.header("Student dashboard")
    s=safe_query("SELECT s.*,d.name department FROM students s LEFT JOIN departments d ON d.id=s.department_id WHERE s.user_id=%s",(user["id"],),"one")
    if not s: st.error("Your login is not linked to a student profile."); return
    st.subheader(user["full_name"])
    a,b,c=st.columns(3); a.metric("Register number",s["register_no"]); b.metric("Semester",s["semester"]); c.metric("Department",s["department"] or "Not assigned")
    enroll=safe_query("SELECT e.id enrollment_id,c.course_code,c.course_name,c.credits FROM enrollments e JOIN courses c ON c.id=e.course_id WHERE e.student_id=%s",(s["id"],))
    st.subheader("Enrolled courses")
    if enroll:
        st.dataframe(pd.DataFrame(enroll),use_container_width=True,hide_index=True)
    else:
        st.info("No courses have been assigned to your account yet. Contact the administrator to complete your enrollment.")
    st.subheader("Attendance")
    att=safe_query("SELECT c.course_code,c.course_name,COUNT(a.id) total,SUM(a.status='Present') present FROM enrollments e JOIN courses c ON c.id=e.course_id LEFT JOIN attendance a ON a.enrollment_id=e.id WHERE e.student_id=%s GROUP BY e.id,c.course_code,c.course_name",(s["id"],))
    for x in att:
        pct=100*x["present"]/x["total"] if x["total"] else 0
        st.write(f'{x["course_code"]} — {x["course_name"]}: {pct:.1f}% ({x["present"] or 0}/{x["total"]})')
        st.progress(float(pct) / 100)
    st.subheader("Subject-wise marks")
    marks=safe_query("SELECT c.course_code,c.course_name,m.assessment,m.marks_obtained,m.max_marks FROM marks m JOIN enrollments e ON e.id=m.enrollment_id JOIN courses c ON c.id=e.course_id WHERE e.student_id=%s",(s["id"],))
    if marks:
        st.dataframe(pd.DataFrame(marks),use_container_width=True,hide_index=True)
    else:
        st.info("Your marks will appear here once the administrator or your faculty enters assessment results for your enrolled subjects.")
    st.subheader("Placement opportunities")
    drives=safe_query("SELECT * FROM placements WHERE is_active=1 AND (minimum_cgpa=0 OR minimum_cgpa<=10) ORDER BY application_deadline")
    if drives:
        for d in drives:
            with st.container(border=True):
                st.write(f'**{d["company_name"]} — {d["role_title"]}**')
                st.caption(f'Minimum CGPA: {d["minimum_cgpa"]} | Package: {d["package_lpa"] or "Not specified"} LPA | Deadline: {d["application_deadline"]}')
                if st.button("Apply",key=f'apply_{d["id"]}'):
                    try: execute("INSERT INTO placement_applications(placement_id,student_id) VALUES(%s,%s)",(d["id"],s["id"])); st.success("Application submitted.")
                    except Exception as e: st.error(f"Could not apply: {e}")
    else: st.info("No active placement drives currently.")

if "user" not in st.session_state:
    login_screen()
else:
    user=st.session_state.user
    left,right=st.columns([5,1]); left.write(f'Welcome, **{user["full_name"]}** · {user["role"].title()}')
    if right.button("Log out"): logout()
    if user["role"]=="admin": admin_portal(user)
    elif user["role"]=="faculty": faculty_portal(user)
    else: student_portal(user)
