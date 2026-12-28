import streamlit as st
from fpdf import FPDF

st.set_page_config(page_title="Future Predictor 2040 | Your Future, Your Hope", page_icon="🚀", layout="wide")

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
.links{color:#D1C4E9;font-weight:600}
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
</style>""", unsafe_allow_html=True)

problems = {
 "Study / Exam": {"risk":"Low marks can reduce your confidence","solution":"Study 5 hours daily, keep your phone away and practice","daily":"2 hrs concepts + 2 hrs problems + 1 hr revision","future":"Top college / Government job, your family feels proud"},
 "Career / Job": {"risk":"Without skills, getting a job is difficult","solution":"Master one skill and build a project every day","daily":"2 hrs skill learning + 1 hr project","future":"High salary and a happy work life"},
 "Money / Loan": {"risk":"Growing loans create stress","solution":"Note every expense and start small savings","daily":"Save Rs.50 + write your expense list","future":"Loans cleared and savings for your own home"},
 "Health": {"risk":"Poor sleep and food create health problems","solution":"Sleep 7 hours and walk 30 minutes daily","daily":"Walk + 2L water + sleep by 10 PM","future":"Fit, energetic and healthy body"},
 "Stress": {"risk":"Stress can affect your health","solution":"Talk to your family and practice deep breathing","daily":"10 minutes meditation + time outdoors","future":"Peaceful mind and a clear life"},
 "Family": {"risk":"Distance between family members can grow","solution":"Sit calmly, talk and listen to their side","daily":"30 minutes family time without phone","future":"Happy family and strong support"},
 "Phone Addiction": {"risk":"Your valuable time is lost","solution":"Use app timers and keep phone in another room","daily":"Phone maximum 2 hours","future":"Your marks and skills both improve"},
 "Climate / City": {"risk":"Heat and water problems by 2040","solution":"Save water and plant trees","daily":"Reduce plastic and save water","future":"Safe, green and healthy city"},
}

def clean_text(t):
    return str(t).encode("ascii", "ignore").decode()

def analyze_problem(problem, detail):
    text = (problem + " " + detail).lower()
    if any(w in text for w in ["exam","study","marks","forget","gate","college","student","chaduvu"]):
        return {"title":"Study / Exam Problem",
        "truth":"Your problem is not intelligence. Your problem is revision, phone distraction and studying without a plan. Most students read many hours but revise zero times, so they forget.",
        "causes":["Reading without writing and practice","No revision after 1 day, 7 days, 30 days","Phone checking between study sessions","Studying all subjects randomly, no priority","Sleep less, so memory becomes weak"],
        "solution":["Study 50 minutes focus + 10 minutes break. Phone in another room.","Close book and write what you remember. This is active recall.","Revise same topic tomorrow, after 7 days, after 30 days.","Solve previous questions daily. Exam is a practice game.","Keep one mistake notebook. Read it every Sunday."],
        "daily":["05:30 Wake up, water, sunlight 10 minutes","06:00 Exercise / walk 30 minutes","08:00-10:00 Hard subject, phone away","10:15-12:00 Second subject + written practice","03:00-05:00 Questions / previous papers","07:00-08:00 Revision of today topics","09:30-10:00 Mistake notebook + plan tomorrow","10:30 Sleep. Memory grows in sleep."],
        "weekly":["Mon-Fri: New topics + daily revision","Saturday: Full week test, 2 hours","Sunday: Weak topics + mistake notebook"],
        "dont":["Do not study 10 hours one day and zero next day","Do not only watch videos, write and solve","Do not compare with toppers daily"]}
    if any(w in text for w in ["money","loan","debt","salary","poor","dabbu"]):
        return {"title":"Money / Loan Problem",
        "truth":"Money problem will not solve by earning more only. It solves when you control expense, clear high interest loan first, and increase skill income slowly.",
        "causes":["No expense tracking","Loan interest growing every month","No emergency savings","Spending to show others","Only one income source"],
        "solution":["Write every rupee expense daily for 30 days.","Clear highest interest loan first.","Save first, spend later. Rs.50 daily is Rs.18,250 in one year.","Stop new loan for phone and show-off items.","Learn one income skill: editing, coding, sales, repair, teaching."],
        "daily":["Morning: Check yesterday expense","Day: No unnecessary online order","Night: Write expense + save Rs.50 or more"],
        "weekly":["Sunday: Total week expense check","Sunday: Plan next week money","Month 1st: Pay loan / bills first"],
        "dont":["Do not take new loan to pay old loan without plan","Do not do betting with loan money","Do not hide money problem from family"]}
    if any(w in text for w in ["job","career","interview","work","skill","unemployed"]):
        return {"title":"Career / Job Problem",
        "truth":"Companies do not give job for degree only. They give job when you show skill, project and communication.",
        "causes":["Learning many things, mastering nothing","No project to show","Resume has only subjects, no results","Fear of interview and English"],
        "solution":["Pick ONE skill for 90 days.","Build 3 small projects and put them online.","Explain your project in simple English in 2 minutes.","Apply daily to 5 jobs and prepare asked questions.","Take internship or freelance first. Experience beats waiting."],
        "daily":["2 hours skill learning","1 hour project building","30 minutes English speaking","30 minutes job apply"],
        "weekly":["Saturday: Finish one project part","Sunday: Update resume and portfolio"],
        "dont":["Do not wait for perfect job for years","Do not write skills you do not know in resume"]}
    if any(w in text for w in ["stress","tension","sad","depress","anxiety","fear","alone"]):
        return {"title":"Stress / Mind Problem",
        "truth":"Stress means your mind is carrying too much alone. You are not weak. You need sleep, movement, talking to a person, and one small task at a time.",
        "causes":["Overthinking about future","Less sleep, phone at night","Comparing with social media","Talking to nobody"],
        "solution":["Sleep by 10:30 PM for 7 days.","Walk 30 minutes daily in sunlight.","Talk to one trusted person.","Write worries on paper, then one small action for today.","If stress is high for many days, talk to a doctor or counselor."],
        "daily":["Morning sunlight + walk","Work in 25 minute small tasks","Evening family / friend talk","Night: Write 3 good things","10:30 Sleep, phone away"],
        "weekly":["Sunday: Park / family time","Sunday: Only 3 goals for next week"],
        "dont":["Do not scroll sad reels for hours","Do not stay alone in room full day"]}
    if any(w in text for w in ["health","weight","fat","sick","pain","sleep","body"]):
        return {"title":"Health Problem",
        "truth":"Health changes by sleep, food, walk and water repeated daily for 90 days.",
        "causes":["Sleep late","Outside food and sugar daily","No exercise","Less water"],
        "solution":["Walk 30-45 minutes daily.","Sleep 7-8 hours at same time.","Half plate vegetables, quarter protein, quarter rice.","Drink 2 litres water, reduce sugar drinks.","If sickness continues, see a doctor."],
        "daily":["06:00 Walk / exercise","Protein breakfast, less sugar","Home food lunch","10 minutes walk after dinner","10:30 Sleep"],
        "weekly":["Sunday: Weight check once","Sunday: Plan food for week"],
        "dont":["Do not do crash diet","Do not take unknown powders"]}
    if any(w in text for w in ["phone","instagram","reels","youtube","game","addiction"]):
        return {"title":"Phone Addiction Problem",
        "truth":"Phone is designed to steal your time. Willpower alone will fail. You need distance, timer and replacement habit.",
        "causes":["Phone near bed and study table","Reels give quick happiness","No fixed phone time"],
        "solution":["Phone in another room during study.","App timer: social media maximum 1 hour daily.","No phone first 1 hour and last 1 hour of day.","Turn off unnecessary notifications today."],
        "daily":["Morning 1 hour no phone","Study time phone away","Phone time 1 hour evening only","Night phone away from bed"],
        "weekly":["Sunday: Check screen time, reduce next week"],
        "dont":["Do not keep phone under pillow","Do not open reels during study"]}
    p = problems[problem]
    return {"title":problem,
    "truth":"Every big problem becomes small when you divide it into daily action. Your future changes by habit, not by one big day.",
    "causes":["No clear daily plan","Waiting for motivation","Comparing with others","Giving up after few days"],
    "solution":[p["solution"],"Write your problem and one action for today.","Do it daily for 30 days before judging result.","Take help from family or teacher."],
    "daily":["05:30 Wake up","06:00 Walk / exercise","08:00 Main work / study","05:00 " + p["daily"],"09:30 Plan tomorrow","10:30 Sleep"],
    "weekly":["Mon-Fri: Follow daily plan","Saturday: Check progress","Sunday: Rest and plan"],
    "dont":["Do not wait for perfect day","Do not give up in first 7 days"]}

def create_pdf(name, age, problem, goal, score, tip, detail=""):
    info = analyze_problem(problem, detail)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_margins(10, 10, 10)
    pdf.add_page()
    pdf.set_xy(10, 10)
    pdf.set_fill_color(124,77,255); pdf.set_text_color(255,255,255); pdf.set_font("Helvetica","B",20)
    pdf.cell(0,16,"Future Predictor 2040 Report",ln=True,align="C",fill=True)
    pdf.set_text_color(0,0,0); pdf.ln(6)
    def heading(t):
        pdf.ln(4); pdf.set_x(10); pdf.set_fill_color(0,229,255); pdf.set_font("Helvetica","B",14)
        pdf.cell(0,10,clean_text(t),ln=True,fill=True); pdf.set_font("Helvetica","",12)
    def line(t):
        pdf.set_x(10); pdf.multi_cell(0,8,clean_text(t))
    pdf.set_font("Helvetica","",12)
    line(f"Name: {name}"); line(f"Age: {age}")
    line(f"Your Problem: {detail if detail else problem}")
    line(f"Problem Type: {info['title']}"); line(f"Goal: {goal}"); line(f"Future Score: {score}/100")
    heading("1. Genuine Truth About Your Problem"); line(info["truth"])
    heading("2. Real Causes")
    for i,x in enumerate(info["causes"],1): line(f"{i}. {x}")
    heading("3. Real Solution - Step By Step")
    for i,x in enumerate(info["solution"],1): line(f"Step {i}: {x}")
    heading("4. Daily Schedule")
    for x in info["daily"]: line("- " + x)
    heading("5. Weekly Planning")
    for x in info["weekly"]: line("- " + x)
    heading("6. Do Not Do This")
    for x in info["dont"]: line("- " + x)
    heading("7. 90 Days Plan")
    line("Day 1-30: Build habit. Follow daily schedule.")
    line("Day 31-60: Increase level. Track progress every Sunday.")
    line("Day 61-90: Test result. Fix weak points.")
    heading("8. Your Future Planning")
    line("2026: Start today, habit building year.")
    line("2027: Visible change, confidence increases.")
    line("2030: Stable life, skill and income grow.")
    line("2035: Peaceful, happy and secure life.")
    line("2040: " + problems[problem]["future"])
    heading("Final Message"); line(tip)
    line("Start today. One small step daily becomes a big victory by 2040.")
    return bytes(pdf.output())

st.markdown('<div class="nav"><div class="logo">🚀 FUTURE<span>2040</span></div><div class="links">Home &nbsp; Features &nbsp; Predictor &nbsp; Stories &nbsp; FAQ</div></div>', unsafe_allow_html=True)
st.markdown('<div class="hero"><span class="badge">FOR EVERY HUMAN • 2026 TO 2040</span><h1>Your Future Is<br>Brighter Than You Think</h1><p>Tell your problem in detail. Get genuine solution, daily schedule, weekly planning and a full PDF report until 2040.</p><div class="stats"><div class="stat"><b>8</b><br>Life Problems</div><div class="stat"><b>14 Years</b><br>Future Plan</div><div class="stat"><b>100%</b><br>Free For All</div><div class="stat"><b>PDF</b><br>Full Report</div></div></div>', unsafe_allow_html=True)
st.image("https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1600", use_container_width=True)

st.markdown('<div class="section"><h2>Why People Love This Website?</h2><p>Simple. Positive. Useful for every human.</p></div>', unsafe_allow_html=True)
f1,f2,f3 = st.columns(3)
with f1: st.markdown('<div class="mini"><h2>Hope First</h2><p>Not fear, confidence. You feel positive the moment you open this website.</p></div>', unsafe_allow_html=True)
with f2: st.markdown('<div class="mini"><h2>Genuine Answer</h2><p>Real causes and real solution for your problem, not general words.</p></div>', unsafe_allow_html=True)
with f3: st.markdown('<div class="mini"><h2>Full PDF Plan</h2><p>Daily schedule, weekly planning, 90 days plan and 2040 planning.</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section"><h2>How It Works?</h2><p>Only 3 simple steps</p></div>', unsafe_allow_html=True)
h1,h2,h3 = st.columns(3)
with h1: st.markdown('<div class="mini"><h2>1. Tell Your Problem</h2><p>Write your problem in detail, like you tell a friend.</p></div>', unsafe_allow_html=True)
with h2: st.markdown('<div class="mini"><h2>2. See Your Future</h2><p>Best, Normal and Risk futures with your Future Score.</p></div>', unsafe_allow_html=True)
with h3: st.markdown('<div class="mini"><h2>3. Download PDF</h2><p>Full planning and schedule report for your problem.</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section"><h2>Try Your Future Now</h2><p>Free, in 10 seconds see your 2040 plan</p></div>', unsafe_allow_html=True)
st.markdown('<div class="glass">', unsafe_allow_html=True)
a,b = st.columns(2)
with a:
    name = st.text_input("Your Name", placeholder="Ex: Ram")
    age = st.slider("Your Age", 10, 70, 20)
    problem = st.selectbox("Your Problem", list(problems.keys()))
    goal = st.text_input("Your Dream / Goal", placeholder="Ex: Happy Life")
    detail = st.text_area("Tell Your Problem In Detail", placeholder="Ex: I study daily but I forget everything, phone is disturbing me, exam in 2 months")
with b:
    hours = st.slider("Hours For Yourself Daily", 0, 10, 3)
    sleep = st.slider("Sleep Hours", 3, 10, 7)
    phone = st.slider("Phone Hours", 0, 12, 4)
    money = st.selectbox("Money Situation", ["Low","Medium","Good"])
predict = st.button("SHOW MY 2040 FUTURE")
st.markdown('</div>', unsafe_allow_html=True)

if predict:
    if not name:
        st.warning("Please enter your name first!")
    else:
        st.balloons()
        score = max(5, min(98, 40 + hours*6 + sleep*3 - phone*4 + (10 if money=="Good" else 5 if money=="Medium" else 0)))
        p = problems[problem]
        info = analyze_problem(problem, detail)
        tip = f"{name}, one small step daily becomes a big victory by 2040!"
        st.success(f"{name}, your future is bright. Here is your genuine plan:")
        st.metric("Future Score", f"{score}/100")
        st.progress(score/100)
        st.info("Genuine Truth: " + info["truth"])
        x,y,z = st.columns(3)
        with x: st.markdown(f'<div class="card best"><h2>BEST 2040</h2><p>{p["future"]}</p></div>', unsafe_allow_html=True)
        with y: st.markdown('<div class="card normal"><h2>NORMAL</h2><p>Average life, you manage everything</p></div>', unsafe_allow_html=True)
        with z: st.markdown(f'<div class="card worst"><h2>RISK</h2><p>{p["risk"]}</p><p>You can stop this by changing today</p></div>', unsafe_allow_html=True)
        st.markdown("### Your Hope Timeline")
        for yr,tx in [("2027","Your new habit starts"),("2030","You become stronger"),("2035","Stable and happy life"),("2040","Your dream life")]:
            st.markdown(f'<div class="plan"><b>{yr}</b> - {tx}</div>', unsafe_allow_html=True)
        st.markdown("### Real Solution")
        for i,s in enumerate(info["solution"],1):
            st.write(f"**Step {i}:** {s}")
        st.markdown("### Daily Schedule")
        for s in info["daily"]:
            st.write("- " + s)
        st.warning(tip)
        st.download_button("Download Full Report (PDF)", create_pdf(name,age,problem,goal,score,tip,detail), f"{name}_2040_Report.pdf", "application/pdf")

st.markdown('<div class="section"><h2>People Stories</h2></div>', unsafe_allow_html=True)
s1,s2,s3 = st.columns(3)
with s1: st.markdown('<div class="mini"><p>"My study stress reduced, I follow the daily plan."</p><b>- Student</b></div>', unsafe_allow_html=True)
with s2: st.markdown('<div class="mini"><p>"The money plan is so simple, I started saving."</p><b>- Young Worker</b></div>', unsafe_allow_html=True)
with s3: st.markdown('<div class="mini"><p>"I felt hope the moment I opened this website."</p><b>- Happy User</b></div>', unsafe_allow_html=True)

st.markdown('<div class="section"><h2>FAQ</h2></div>', unsafe_allow_html=True)
with st.expander("Is this website free?"): st.write("Yes, 100% free. Anyone can use it.")
with st.expander("Is my data saved?"): st.write("No. Your details stay with you only.")
with st.expander("What is in the PDF?"): st.write("Genuine truth, real causes, step-by-step solution, daily schedule, weekly planning, 90 days plan and 2040 planning.")

st.markdown('<div class="footer"><h3 style="color:white">FUTURE PREDICTOR 2040</h3>Home - Features - Predictor - Stories - FAQ<br><br>Your Future Is Brighter Than You Think<br>Made with Hope in Python - 2026</div>', unsafe_allow_html=True)
