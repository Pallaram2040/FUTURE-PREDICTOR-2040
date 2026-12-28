import streamlit as st
from fpdf import FPDF
st.set_page_config(page_title="Future Predictor 2040 | Your Future, Your Hope",page_icon="🚀",layout="wide")
st.markdown("""<style>
#MainMenu,footer,header{visibility:hidden!important;display:none!important}
[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"],[data-testid="stHeader"],.stDeployButton{display:none!important}
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&family=Orbitron:wght@700;900&display=swap');
*{font-family:'Poppins',sans-serif}
.stApp{background:linear-gradient(125deg,#050816,#12002f,#001f3f,#2b0057);background-size:300% 300%;animation:bg 16s ease infinite}
@keyframes bg{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
.block-container{padding:0 2rem 2rem;max-width:1250px}
.nav{position:sticky;top:0;z-index:99;display:flex;justify-content:space-between;align-items:center;padding:16px 22px;background:rgba(5,8,30,.85);backdrop-filter:blur(14px);border-bottom:1px solid #ffffff33;border-radius:0 0 18px 18px}
.logo{font-family:'Orbitron';font-size:22px;font-weight:900;color:white}.logo span{color:#00E5FF}
.links{color:#D1C4E9;font-weight:600;word-spacing:18px}
.hero{padding:65px 10px 35px;text-align:center}
.hero h1{font-family:'Orbitron';font-size:58px;line-height:1.1;margin:10px 0;background:linear-gradient(90deg,#00E5FF,#B388FF,#FF80AB,#00FF88);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.hero p{color:#E1F5FE;font-size:19px;max-width:800px;margin:auto}
.badge{background:#ffffff1f;color:white;padding:7px 18px;border-radius:30px;border:1px solid #fff6}
.stats{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin:25px 0}
.stat{background:#ffffff14;border:1px solid #ffffff33;color:white;border-radius:18px;padding:16px 26px;text-align:center}
.stat b{font-size:26px;color:#00E5FF}
.section{color:white;text-align:center;margin:45px 0 18px}.section h2{font-size:36px;margin:0}.section p{color:#D1C4E9}
.mini{background:#ffffff10;border:1px solid #ffffff2e;color:white;border-radius:20px;padding:22px;height:100%}
.glass{background:#ffffff12;backdrop-filter:blur(16px);border:1px solid #ffffff33;border-radius:24px;padding:26px}
.card{border-radius:20px;padding:20px;color:white;height:100%}
.best{background:linear-gradient(135deg,#00C853,#00E5FF)}.normal{background:linear-gradient(135deg,#7C4DFF,#FF80AB)}.worst{background:linear-gradient(135deg,#D50000,#FF9100)}
.plan{background:#fffffff2;color:#1a1033;border-radius:16px;padding:16px;margin:7px 0}
.stButton>button{background:linear-gradient(90deg,#00E5FF,#B388FF,#FF80AB);color:white;font-weight:800;width:100%;height:56px;border-radius:30px;font-size:18px;border:none}
label{color:white!important;font-weight:600!important}
.footer{margin-top:55px;padding:35px 20px;background:#03051add;border-top:1px solid #fff3;border-radius:22px;color:#B39DDB;text-align:center}
</style>""",unsafe_allow_html=True)
st.markdown('<div class="nav"><div class="logo">🚀 FUTURE<span>2040</span></div><div class="links">Home &nbsp; Features &nbsp; Predictor &nbsp; Stories &nbsp; FAQ</div></div>',unsafe_allow_html=True)
st.markdown('<div class="hero"><span class="badge">FOR EVERY HUMAN • 2026 TO 2040</span><h1>Your Future Is<br>Brighter Than You Think</h1><p>Whatever problem you face, Future Predictor 2040 gives you hope, a clear solution, and a step-by-step plan until 2040.</p><div class="stats"><div class="stat"><b>8</b><br>Life Problems</div><div class="stat"><b>14 Years</b><br>Future Plan</div><div class="stat"><b>100%</b><br>Free For All</div><div class="stat"><b>PDF</b><br>Hope Report</div></div></div>',unsafe_allow_html=True)
st.image("https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1600",use_container_width=True)
st.markdown('<div class="section"><h2>Why People Love This Website?</h2><p>Simple. Positive. Useful for every human.</p></div>',unsafe_allow_html=True)
f1,f2,f3=st.columns(3)
with f1: st.markdown('<div class="mini"><h2>Hope First</h2><p>Not fear, confidence. You feel positive the moment you open this website.</p></div>',unsafe_allow_html=True)
with f2: st.markdown('<div class="mini"><h2>2040 Timeline</h2><p>2027, 2030, 2035, 2040 - see clearly how your life can change.</p></div>',unsafe_allow_html=True)
with f3: st.markdown('<div class="mini"><h2>Daily Plan</h2><p>No big lectures. Just one small step to follow every day.</p></div>',unsafe_allow_html=True)
st.markdown('<div class="section"><h2>How It Works?</h2><p>Only 3 simple steps</p></div>',unsafe_allow_html=True)
h1,h2,h3=st.columns(3)
with h1: st.markdown('<div class="mini"><h2>1. Tell Your Problem</h2><p>Study, Job, Money, Health, Stress - select any one.</p></div>',unsafe_allow_html=True)
with h2: st.markdown('<div class="mini"><h2>2. See Your Future</h2><p>Best, Normal and Risk futures with your Future Score.</p></div>',unsafe_allow_html=True)
with h3: st.markdown('<div class="mini"><h2>3. Follow The Plan</h2><p>Follow the daily plan and download your PDF report.</p></div>',unsafe_allow_html=True)
problems={
 "Study / Exam":{"risk":"Low marks can reduce your confidence","solution":"Study 5 hours daily, keep your phone away and practice","daily":"2 hrs concepts + 2 hrs problems + 1 hr revision","future":"Top college / Government job, your family feels proud"},
 "Career / Job":{"risk":"Without skills, getting a job is difficult","solution":"Master one skill and build a project every day","daily":"2 hrs skill learning + 1 hr project","future":"High salary and a happy work life"},
 "Money / Loan":{"risk":"Growing loans create stress","solution":"Note every expense and start small savings","daily":"Save Rs.50 + write your expense list","future":"Loans cleared and savings for your own home"},
 "Health":{"risk":"Poor sleep and food create health problems","solution":"Sleep 7 hours and walk 30 minutes daily","daily":"Walk + 2L water + sleep by 10 PM","future":"Fit, energetic and healthy body"},
 "Stress":{"risk":"Stress can affect your health","solution":"Talk to your family and practice deep breathing","daily":"10 minutes meditation + time outdoors","future":"Peaceful mind and a clear life"},
 "Family":{"risk":"Distance between family members can grow","solution":"Sit calmly, talk and listen to their side","daily":"30 minutes family time without phone","future":"Happy family and strong support"},
 "Phone Addiction":{"risk":"Your valuable time is lost","solution":"Use app timers and keep phone in another room","daily":"Phone maximum 2 hours","future":"Your marks and skills both improve"},
 "Climate / City":{"risk":"Heat and water problems by 2040","solution":"Save water and plant trees","daily":"Reduce plastic and save water","future":"Safe, green and healthy city"},
}
def clean_text(t):
    return t.encode("ascii","ignore").decode()

def create_pdf(name,age,problem,goal,score,tip):
    p = problems[problem]
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_margins(10, 10, 10)
    pdf.add_page()
    pdf.set_xy(10, 10)
    pdf.set_fill_color(124,77,255)
    pdf.set_text_color(255,255,255)
    pdf.set_font("Helvetica","B",20)
    pdf.cell(0,16,"Future Predictor 2040 Report",ln=True,align="C",fill=True)
    pdf.set_text_color(0,0,0)
    pdf.ln(6)

    def heading(text):
        pdf.ln(4)
        pdf.set_x(10)
        pdf.set_fill_color(0,229,255)
        pdf.set_font("Helvetica","B",14)
        pdf.cell(0,10,clean_text(text),ln=True,fill=True)
        pdf.set_font("Helvetica","",12)

    def line(text):
        pdf.set_x(10)
        pdf.multi_cell(0,8,clean_text(text))

    pdf.set_font("Helvetica","",12)
    line(f"Name: {name}")
    line(f"Age: {age}")
    line(f"Problem: {problem}")
    line(f"Goal: {goal}")
    line(f"Future Score: {score}/100")

    heading("1. Your Solution")
    line(p['solution'])
    line(f"Your 2040 Life: {p['future']}")
    line(tip)

    heading("2. Daily Schedule")
    line("05:30 AM - Wake up, water, fresh air")
    line("06:00 AM - Exercise / Walk 30 minutes")
    line("07:00 AM - Bath, breakfast, plan your day")
    line("08:00 AM - Main work / study session 1")
    line("11:00 AM - Small break, no phone scrolling")
    line("11:30 AM - Main work / study session 2")
    line("01:00 PM - Lunch and rest")
    line("03:00 PM - Practice / project / skill work")
    line(f"05:00 PM - Daily Plan: {p['daily']}")
    line("07:00 PM - Family time, walk, light exercise")
    line("08:30 PM - Dinner, plan tomorrow")
    line("09:30 PM - Revision / reading, phone away")
    line("10:30 PM - Sleep")

    heading("3. Weekly Planning")
    line("Monday to Friday - Follow daily schedule fully")
    line("Saturday - Revise whole week, clear pending work")
    line("Sunday - Rest, family time, plan next week")
    line("Every Sunday night - Write 3 goals for next week")

    heading("4. 90 Days Plan")
    line("Day 1 to 30 - Build habit. Do daily plan without missing.")
    line("Day 31 to 60 - Increase speed. Practice more, phone less.")
    line("Day 61 to 90 - Test yourself. See your progress and improve weak points.")

    heading("5. Year Planning Until 2040")
    line("2026 - Start today. Small step every day.")
    line("2027 - Your new habit becomes strong.")
    line("2028 - First big result. Confidence increases.")
    line("2030 - You become skilled and stable.")
    line("2035 - Good income, happy and peaceful life.")
    line("2040 - Your dream life. " + p['future'])

    heading("6. Monthly Checklist")
    line("[ ] Followed daily schedule 25 days?")
    line("[ ] Saved money this month?")
    line("[ ] Learned one new skill / topic?")
    line("[ ] Health good? Sleep and exercise done?")
    line("[ ] Next month 3 goals written?")

    heading("Final Message")
    line(f"{name}, do not wait for tomorrow. Start today with one small step.")
    line("One small step daily becomes a big victory by 2040!")

    return bytes(pdf.output())
st.markdown('<div class="section"><h2>Try Your Future Now</h2><p>Free, in 10 seconds see your 2040 plan</p></div>',unsafe_allow_html=True)
st.markdown('<div class="glass">',unsafe_allow_html=True)
a,b=st.columns(2)
with a:
    name=st.text_input("Your Name",placeholder="Ex: Ram")
    age=st.slider("Your Age",10,70,20)
    problem=st.selectbox("Your Problem",list(problems.keys()))
    goal=st.text_input("Your Dream / Goal",placeholder="Ex: Happy Life")
with b:
    hours=st.slider("Hours For Yourself Daily",0,10,3)
    sleep=st.slider("Sleep Hours",3,10,7)
    phone=st.slider("Phone Hours",0,12,4)
    money=st.selectbox("Money Situation",["Low","Medium","Good"])
predict=st.button("SHOW MY 2040 FUTURE")
st.markdown('</div>',unsafe_allow_html=True)
if predict:
    if not name:
        st.warning("Please enter your name first!")
    else:
        st.balloons()
        score=max(5,min(98,40+hours*6+sleep*3-phone*4+(10 if money=="Good" else 5 if money=="Medium" else 0)))
        p=problems[problem]
        tip=f"{name}, one small step daily becomes a big victory by 2040!"
        st.success(f"{name}, your future is bright. Here is your plan:")
        st.metric("Future Score",f"{score}/100")
        st.progress(score/100)
        x,y,z=st.columns(3)
        with x: st.markdown(f'<div class="card best"><h2>BEST 2040</h2><p>{p["future"]}</p></div>',unsafe_allow_html=True)
        with y: st.markdown('<div class="card normal"><h2>NORMAL</h2><p>Average life, you manage everything</p></div>',unsafe_allow_html=True)
        with z: st.markdown(f'<div class="card worst"><h2>RISK</h2><p>{p["risk"]}</p><p>You can stop this by changing today</p></div>',unsafe_allow_html=True)
        st.markdown("### Your Hope Timeline")
        for yr,tx in [("2027","Your new habit starts"),("2030","You become stronger"),("2035","Stable and happy life"),("2040","Your dream life")]:
            st.markdown(f'<div class="plan"><b>{yr}</b> - {tx}</div>',unsafe_allow_html=True)
        st.info(f"Solution: {p['solution']}")
        st.success(f"Daily Plan: {p['daily']}")
        st.warning(tip)
        st.download_button("Download Report (PDF)",create_pdf(name,age,problem,goal,score,tip),f"{name}_2040_Report.pdf","application/pdf")
st.markdown('<div class="section"><h2>People Stories</h2></div>',unsafe_allow_html=True)
s1,s2,s3=st.columns(3)
with s1: st.markdown('<div class="mini"><p>"My study stress reduced, I follow the daily plan."</p><b>- Student</b></div>',unsafe_allow_html=True)
with s2: st.markdown('<div class="mini"><p>"The money plan is so simple, I started saving."</p><b>- Young Worker</b></div>',unsafe_allow_html=True)
with s3: st.markdown('<div class="mini"><p>"I felt hope the moment I opened this website."</p><b>- Happy User</b></div>',unsafe_allow_html=True)
st.markdown('<div class="section"><h2>FAQ</h2></div>',unsafe_allow_html=True)
with st.expander("Is this website free?"): st.write("Yes, 100% free. Anyone can use it.")
with st.expander("Is my data saved?"): st.write("No. Your details stay with you only.")
with st.expander("How does it plan until 2040?"): st.write("Based on your problem, hours, sleep and phone use, it gives a timeline and daily plan.")
st.markdown('<div class="footer"><h3 style="color:white">FUTURE PREDICTOR 2040</h3>Home - Features - Predictor - Stories - FAQ<br><br>Your Future Is Brighter Than You Think<br>Made with Hope in Python - 2026</div>',unsafe_allow_html=True)
