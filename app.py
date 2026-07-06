import os, json, re, uuid
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import generate_password_hash, check_password_hash
from career_data import CAREERS, INTEREST_OPTIONS, EDUCATION_LEVELS, WORK_ENVIRONMENTS, SUGGESTED_SKILLS
from enhanced_chat import get_enhanced_chat_reply

app = Flask(__name__)
app.secret_key = "careerpath-secret-2024"

DB_FILE = "db.json"

# ─── Local DB ────────────────────────────────────────────────────────────────

def load_db():
    if not os.path.exists(DB_FILE):
        return {"users": {}, "profiles": {}, "recommendations": {}, "saved": {}, "careers": []}
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2)

def init_db():
    db = load_db()
    if not db.get("careers"):
        db["careers"] = CAREERS
        save_db(db)

# ─── Context Processor ───────────────────────────────────────────────────────

@app.context_processor
def inject_user():
    return {"current_user": session.get("user")}

@app.template_filter("urlencode")
def urlencode_filter(s):
    from urllib.parse import quote
    return quote(str(s), safe="")

# ─── Helpers ─────────────────────────────────────────────────────────────────

def require_login(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("user"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

def require_admin(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        user = session.get("user")
        if not user:
            return redirect(url_for("login"))
        db = load_db()
        profile = db["profiles"].get(user["id"], {})
        if profile.get("role") != "admin":
            return redirect(url_for("dashboard"))
        return f(*args, **kwargs)
    return decorated

EDU_ORDER = ["school_student", "diploma", "undergraduate", "postgraduate", "phd", "professional_certification"]

def analyze_career(profile):
    db = load_db()
    careers = [c for c in db.get("careers", []) if c.get("is_active", True)]
    edu = profile.get("education_level", "undergraduate")
    edu_idx = EDU_ORDER.index(edu) if edu in EDU_ORDER else 2
    user_skills = [s.lower() for s in (profile.get("skills") or [])]
    user_interests = profile.get("interests") or []
    user_env = profile.get("work_environment", "")
    user_leadership = profile.get("leadership_interest", False)

    scored = []
    for c in careers:
        score = 0
        req_edu = c.get("min_education", "undergraduate")
        req_idx = EDU_ORDER.index(req_edu) if req_edu in EDU_ORDER else 2
        diff = edu_idx - req_idx
        if diff >= 0: score += 25
        elif diff == -1: score += 15
        else: score += 5

        c_interests = c.get("interest_tags") or []
        matched_i = len([i for i in user_interests if i in c_interests])
        score += int((matched_i / max(len(c_interests), 1)) * 30)

        req_skills = [s.lower() for s in (c.get("required_skills") or [])]
        matched_s = [s for s in user_skills if any(s in rs or rs in s for rs in req_skills)]
        score += int((len(matched_s) / max(len(req_skills), 1)) * 25)

        c_envs = c.get("work_environment") or []
        if user_env in c_envs: score += 10
        elif c_envs: score += 3

        if c.get("leadership_required") and user_leadership: score += 10
        elif not c.get("leadership_required"): score += 5

        score = min(100, score)
        missing = [s for s in (c.get("required_skills") or []) if s.lower() not in user_skills]
        scored.append({**c, "compatibility_score": score, "missing_skills": missing})

    scored.sort(key=lambda x: x["compatibility_score"], reverse=True)
    top5 = scored[:5]
    for i, c in enumerate(top5):
        c["rank"] = i + 1

    overall = int(sum(c["compatibility_score"] for c in top5) / max(len(top5), 1)) if top5 else 0
    msg = ("Excellent match! You're well-prepared." if overall >= 80 else
           "Good potential! A few skills to build." if overall >= 60 else
           "Promising start! Focus on skill development." if overall >= 40 else
           "Early stage — great time to start learning!")
    return top5, overall, msg

# ─── Auth ─────────────────────────────────────────────────────────────────────

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if not full_name or not username or not email or not password:
            flash("All fields are required", "error")
            return render_template("register.html")
        if password != confirm:
            flash("Passwords do not match", "error")
            return render_template("register.html")
        if len(password) < 6:
            flash("Password must be at least 6 characters", "error")
            return render_template("register.html")

        db = load_db()
        if any(u.get("email") == email for u in db["users"].values()):
            flash("Email already registered", "error")
            return render_template("register.html")
        if any(p.get("username") == username for p in db["profiles"].values()):
            flash("Username already taken", "error")
            return render_template("register.html")

        uid = str(uuid.uuid4())
        db["users"][uid] = {"id": uid, "email": email, "password": generate_password_hash(password), "created_at": datetime.now().isoformat()}
        db["profiles"][uid] = {"id": uid, "username": username, "full_name": full_name, "email": email, "role": "user", "created_at": datetime.now().isoformat()}
        save_db(db)
        session["user"] = {"id": uid, "email": email}
        flash("Account created! Complete your profile.", "success")
        return redirect(url_for("profile"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        db = load_db()
        user = next((u for u in db["users"].values() if u.get("email") == email), None)
        if user and check_password_hash(user["password"], password):
            session["user"] = {"id": user["id"], "email": email}
            profile = db["profiles"].get(user["id"], {})
            if profile.get("role") == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("dashboard"))
        flash("Invalid email or password", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

# ─── Public ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", interest_options=INTEREST_OPTIONS)

@app.route("/explore")
@require_login
def explore():
    db = load_db()
    careers = [c for c in db.get("careers", []) if c.get("is_active", True)]
    category = request.args.get("category", "All")
    search = request.args.get("search", "").lower()
    if category != "All":
        careers = [c for c in careers if category in (c.get("interest_tags") or [])]
    if search:
        careers = [c for c in careers if search in c["career_title"].lower() or search in (c.get("description","")).lower()]
    user = session.get("user")
    saved_ids = []
    if user:
        saved_ids = [s["career_title"] for s in db.get("saved", {}).get(user["id"], [])]
    return render_template("explore.html", careers=careers, interest_options=INTEREST_OPTIONS,
                           selected_category=category, search=search, saved_ids=saved_ids)

@app.route("/career/<career_title>")
@require_login
def career_detail(career_title):
    from urllib.parse import unquote
    career_title = unquote(career_title)
    db = load_db()
    career = next((c for c in db.get("careers", []) if c["career_title"] == career_title), None)
    if not career:
        return redirect(url_for("explore"))
    user = session.get("user")
    user_rec = None
    is_saved = False
    if user:
        recs = db.get("recommendations", {}).get(user["id"], [])
        user_rec = next((r for r in recs if r["career_title"] == career_title), None)
        saved = db.get("saved", {}).get(user["id"], [])
        is_saved = any(s["career_title"] == career_title for s in saved)
    return render_template("career_detail.html", career=career, user_rec=user_rec, is_saved=is_saved)

# ─── User ─────────────────────────────────────────────────────────────────────

@app.route("/dashboard")
@require_login
def dashboard():
    user = session.get("user")
    db = load_db()
    profile = db["profiles"].get(user["id"], {})
    recs = db.get("recommendations", {}).get(user["id"], [])
    saved = db.get("saved", {}).get(user["id"], [])
    saved_count = len(saved)
    skills_count = len(profile.get("skills") or [])
    overall = int(sum(r["compatibility_score"] for r in recs) / max(len(recs), 1)) if recs else 0
    profile_complete = all([profile.get("education_level"), profile.get("interests"), profile.get("work_environment")])
    return render_template("dashboard.html", profile=profile, recs=recs[:3], saved=saved[:3],
                           skills_count=skills_count, saved_count=saved_count,
                           overall_readiness=overall, profile_complete=profile_complete)

@app.route("/profile", methods=["GET", "POST"])
@require_login
def profile():
    user = session.get("user")
    db = load_db()
    profile_data = db["profiles"].get(user["id"], {})

    if request.method == "POST":
        skills_raw = request.form.get("skills", "")
        skills = [s.strip() for s in re.split(r"[,\n]", skills_raw) if s.strip()]
        interests = request.form.getlist("interests")
        no_skills = request.form.get("no_skills") == "on"

        profile_data.update({
            "full_name": request.form.get("full_name", "").strip(),
            "education_level": request.form.get("education_level", ""),
            "interests": interests,
            "skills": [] if no_skills else skills,
            "skill_level": request.form.get("skill_level", "beginner"),
            "work_environment": request.form.get("work_environment", ""),
            "leadership_interest": request.form.get("leadership_interest") == "true",
            "updated_at": datetime.now().isoformat()
        })
        db["profiles"][user["id"]] = profile_data

        careers, readiness, msg = analyze_career(profile_data)
        db.setdefault("recommendations", {})[user["id"]] = careers
        save_db(db)
        flash("Profile saved! Here are your career matches.", "success")
        return redirect(url_for("results"))

    return render_template("profile.html", profile=profile_data,
                           interest_options=INTEREST_OPTIONS,
                           education_levels=EDUCATION_LEVELS,
                           work_environments=WORK_ENVIRONMENTS,
                           suggested_skills=SUGGESTED_SKILLS)

@app.route("/results")
@require_login
def results():
    user = session.get("user")
    db = load_db()
    profile = db["profiles"].get(user["id"], {})
    recs = db.get("recommendations", {}).get(user["id"], [])
    overall = int(sum(r["compatibility_score"] for r in recs) / max(len(recs), 1)) if recs else 0
    msg = ("Excellent match! You're well-prepared." if overall >= 80 else
           "Good potential! A few skills to build." if overall >= 60 else
           "Promising start! Focus on skill development." if overall >= 40 else
           "Early stage — great time to start learning!")
    saved_ids = [s["career_title"] for s in db.get("saved", {}).get(user["id"], [])]
    return render_template("results.html", profile=profile, recs=recs,
                           overall=overall, readiness_msg=msg, saved_ids=saved_ids)

@app.route("/saved")
@require_login
def saved_careers():
    user = session.get("user")
    db = load_db()
    saved = db.get("saved", {}).get(user["id"], [])
    return render_template("saved.html", saved=saved)

@app.route("/chat")
def chat():
    user = session.get("user")
    db = load_db()
    profile = db["profiles"].get(user["id"], {}) if user else {}
    return render_template("chat.html", profile=profile)

# ─── API ──────────────────────────────────────────────────────────────────────

@app.route("/api/save-career", methods=["POST"])
@require_login
def api_save_career():
    user = session.get("user")
    data = request.json
    title = data.get("career_title")
    db = load_db()
    db.setdefault("saved", {}).setdefault(user["id"], [])
    existing = next((s for s in db["saved"][user["id"]] if s["career_title"] == title), None)
    if existing:
        db["saved"][user["id"]] = [s for s in db["saved"][user["id"]] if s["career_title"] != title]
        save_db(db)
        return jsonify({"saved": False})
    db["saved"][user["id"]].append({
        "career_title": title,
        "compatibility_score": data.get("compatibility_score", 0),
        "avg_salary_inr": data.get("avg_salary_inr", ""),
        "growth_potential": data.get("growth_potential", ""),
        "saved_at": datetime.now().isoformat()
    })
    save_db(db)
    return jsonify({"saved": True})

@app.route("/api/refresh-matches", methods=["POST"])
@require_login
def api_refresh_matches():
    user = session.get("user")
    db = load_db()
    profile = db["profiles"].get(user["id"], {})
    careers, readiness, msg = analyze_career(profile)
    db.setdefault("recommendations", {})[user["id"]] = careers
    save_db(db)
    return jsonify({"success": True, "readiness": readiness, "message": msg})

@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.json
    messages = data.get("messages", [])
    last_msg = messages[-1]["content"] if messages else ""

    # Enhanced ChatGPT-like career chat responses
    reply = get_enhanced_chat_reply(last_msg)
    return jsonify({"reply": reply})

@app.route("/api/learning-plan", methods=["POST"])
@require_login
def api_learning_plan():
    user = session.get("user")
    data = request.json
    career_title = data.get("career_title", "")
    db = load_db()
    profile = db["profiles"].get(user["id"], {})
    career = next((c for c in db.get("careers", []) if c["career_title"] == career_title), {})
    user_skills = [s.lower() for s in (profile.get("skills") or [])]
    missing = [s for s in (career.get("required_skills") or []) if s.lower() not in user_skills]

    platforms = ["Coursera", "Udemy", "YouTube", "LinkedIn Learning", "edX", "NPTEL"]
    courses = [{"skill": s, "course_name": f"Complete {s} Masterclass",
                "platform": platforms[i % len(platforms)], "duration": f"{(i+1)*2+2} weeks",
                "level": "Beginner" if i < 2 else "Intermediate"} for i, s in enumerate(missing[:5])]

    return jsonify({
        "time_to_next_level": "6-12 months",
        "missing_skills": missing,
        "courses": courses,
        "milestones": ["Complete foundational courses", "Build 2-3 portfolio projects",
                       "Get certified in core skills", "Apply for entry-level roles"],
        "daily_tip": "Dedicate 1-2 hours daily to learning. Consistency beats intensity — even 30 minutes a day adds up to 180+ hours a year!"
    })

def get_chat_reply(msg):
    msg = msg.lower()
    if any(w in msg for w in ["ias", "upsc", "civil service", "government"]):
        return "🏛️ To become an IAS Officer:\n\n1. Complete graduation in any subject\n2. Prepare for UPSC CSE (2-3 years recommended)\n3. Clear Prelims → Mains → Interview\n4. Join LBSNAA training in Mussoorie\n\n💰 Salary: ₹7,00,000 – ₹20,00,000/year\n\nKey subjects: History, Geography, Polity, Economics, Current Affairs. Start with NCERT books!"
    if any(w in msg for w in ["data scientist", "data science", "ml", "machine learning"]):
        return "📊 Data Scientist Career Path:\n\n1. Learn Python + Statistics (3-6 months)\n2. Master Pandas, NumPy, Scikit-learn\n3. Practice on Kaggle competitions\n4. Get Google/AWS ML certification\n5. Build portfolio projects\n\n💰 Salary: ₹6,00,000 – ₹25,00,000/year\n\nTop skills: Python, SQL, TensorFlow, Data Visualization"
    if any(w in msg for w in ["software", "developer", "programmer", "coding", "python"]):
        return "💻 Software Developer Career:\n\n1. Learn Python or JavaScript fundamentals\n2. Study Data Structures & Algorithms\n3. Build projects on GitHub\n4. Contribute to open source\n5. Apply for internships\n\n💰 Salary: ₹4,00,000 – ₹20,00,000/year\n\nBest platforms to learn: LeetCode, HackerRank, freeCodeCamp"
    if any(w in msg for w in ["cybersecurity", "security", "hacking", "ethical"]):
        return "🔐 Cybersecurity Career:\n\n1. Learn networking basics (CompTIA Network+)\n2. Get CEH or CompTIA Security+ certification\n3. Practice on TryHackMe & HackTheBox\n4. Learn Python for scripting\n5. Join as Security Analyst\n\n💰 Salary: ₹5,00,000 – ₹18,00,000/year\n\nHigh demand field in India right now!"
    if any(w in msg for w in ["salary", "pay", "earn", "income", "money"]):
        return "💰 Top Paying Careers in India:\n\n1. Doctor (MBBS+PG): ₹10L – ₹30L/year\n2. Data Scientist: ₹6L – ₹25L/year\n3. Software Developer: ₹4L – ₹20L/year\n4. IAS Officer: ₹7L – ₹20L/year\n5. Financial Analyst: ₹4L – ₹18L/year\n6. UI/UX Designer: ₹4L – ₹20L/year\n\nSalaries vary by city, company & experience."
    if any(w in msg for w in ["design", "ux", "ui", "graphic"]):
        return "🎨 UI/UX Designer Career:\n\n1. Learn Figma (free tool, industry standard)\n2. Study UX principles & user psychology\n3. Build 3-5 case study portfolio\n4. Learn HTML/CSS basics\n5. Apply for junior designer roles\n\n💰 Salary: ₹4,00,000 – ₹20,00,000/year\n\nBest resource: Google UX Design Certificate on Coursera"
    if any(w in msg for w in ["doctor", "mbbs", "medical", "medicine", "neet"]):
        return "🏥 Doctor (MBBS) Career:\n\n1. Clear NEET UG (score 600+)\n2. Complete 5.5 year MBBS program\n3. 1 year compulsory internship\n4. Clear NEET PG for specialization\n5. Complete MD/MS residency\n\n💰 Salary: ₹6,00,000 – ₹30,00,000/year\n\nTop medical colleges: AIIMS, JIPMER, CMC Vellore"
    if any(w in msg for w in ["business", "mba", "entrepreneur", "startup"]):
        return "📊 Business & Entrepreneurship:\n\n🎓 MBA Route:\n- Clear CAT/GMAT → IIM/Top B-School\n- Salary after MBA: ₹8L – ₹25L/year\n\n🚀 Entrepreneur Route:\n- Identify a problem → Build MVP\n- Apply to incubators (IIT, IIM, NASSCOM)\n- Seek angel funding\n\nKey skills: Leadership, Finance, Marketing, Networking"
    if any(w in msg for w in ["fresher", "beginner", "no experience", "just graduated", "new"]):
        return "👋 For Freshers — Best Career Options:\n\n1. 💻 Software Developer — Learn Python/JS, build projects\n2. 📊 Digital Marketing — Get Google certifications (free)\n3. 🎨 UI/UX Design — Learn Figma, build portfolio\n4. 📈 Business Analyst — Learn Excel + SQL\n5. 🎬 Content Creator — Start a YouTube/blog\n\nTip: Focus on one skill, build projects, and apply everywhere!"
    if any(w in msg for w in ["tech", "technology", "it", "computer"]):
        return "💻 Top Tech Careers in India:\n\n1. Software Developer — ₹4L-₹20L\n2. Data Scientist — ₹6L-₹25L\n3. Cybersecurity Analyst — ₹5L-₹18L\n4. UI/UX Designer — ₹4L-₹20L\n5. AI/ML Engineer — ₹8L-₹30L\n\nIndia's IT sector is booming! Companies like TCS, Infosys, Wipro, and startups are hiring heavily."
    return f"Great question! Here are some tips for your career journey:\n\n🎯 Start by identifying your interests and strengths\n📚 Build skills through online courses (Coursera, Udemy, NPTEL)\n💼 Create a strong portfolio or resume\n🤝 Network on LinkedIn\n🇮🇳 India has great opportunities in Tech, Healthcare, Finance & Government\n\nTry asking me about specific careers like 'Data Scientist', 'IAS Officer', 'Software Developer' or 'Doctor' for detailed guidance!"

# ─── Admin ────────────────────────────────────────────────────────────────────

@app.route("/admin")
@require_admin
def admin_dashboard():
    db = load_db()
    users_count = len(db.get("profiles", {}))
    careers_count = len(db.get("careers", []))
    recent_users = sorted(db.get("profiles", {}).values(), key=lambda x: x.get("created_at",""), reverse=True)[:5]
    return render_template("admin/dashboard.html", users_count=users_count,
                           careers_count=careers_count, recent_users=recent_users)

@app.route("/admin/careers")
@require_admin
def admin_careers():
    db = load_db()
    return render_template("admin/careers.html", careers=db.get("careers", []))

@app.route("/admin/careers/new", methods=["GET", "POST"])
@require_admin
def admin_career_new():
    if request.method == "POST":
        db = load_db()
        db.setdefault("careers", []).append({
            "id": str(uuid.uuid4()),
            "career_title": request.form.get("career_title"),
            "description": request.form.get("description"),
            "required_skills": [s.strip() for s in request.form.get("required_skills","").split(",") if s.strip()],
            "min_education": request.form.get("min_education"),
            "work_environment": request.form.getlist("work_environment"),
            "growth_potential": request.form.get("growth_potential"),
            "avg_salary_inr": request.form.get("avg_salary_inr"),
            "roadmap": [s.strip() for s in request.form.get("roadmap","").split("\n") if s.strip()],
            "interest_tags": [s.strip() for s in request.form.get("interest_tags","").split(",") if s.strip()],
            "leadership_required": request.form.get("leadership_required") == "on",
            "is_active": request.form.get("is_active") == "on",
        })
        save_db(db)
        flash("Career added!", "success")
        return redirect(url_for("admin_careers"))
    return render_template("admin/career_form.html", career=None,
                           education_levels=EDUCATION_LEVELS, work_environments=WORK_ENVIRONMENTS,
                           interest_options=INTEREST_OPTIONS)

@app.route("/admin/careers/<career_id>/edit", methods=["GET", "POST"])
@require_admin
def admin_career_edit(career_id):
    db = load_db()
    career = next((c for c in db.get("careers", []) if c.get("id") == career_id), None)
    if request.method == "POST" and career:
        career.update({
            "career_title": request.form.get("career_title"),
            "description": request.form.get("description"),
            "required_skills": [s.strip() for s in request.form.get("required_skills","").split(",") if s.strip()],
            "min_education": request.form.get("min_education"),
            "work_environment": request.form.getlist("work_environment"),
            "growth_potential": request.form.get("growth_potential"),
            "avg_salary_inr": request.form.get("avg_salary_inr"),
            "roadmap": [s.strip() for s in request.form.get("roadmap","").split("\n") if s.strip()],
            "interest_tags": [s.strip() for s in request.form.get("interest_tags","").split(",") if s.strip()],
            "leadership_required": request.form.get("leadership_required") == "on",
            "is_active": request.form.get("is_active") == "on",
        })
        save_db(db)
        flash("Career updated!", "success")
        return redirect(url_for("admin_careers"))
    return render_template("admin/career_form.html", career=career,
                           education_levels=EDUCATION_LEVELS, work_environments=WORK_ENVIRONMENTS,
                           interest_options=INTEREST_OPTIONS)

@app.route("/admin/careers/<career_id>/delete", methods=["POST"])
@require_admin
def admin_career_delete(career_id):
    db = load_db()
    db["careers"] = [c for c in db.get("careers", []) if c.get("id") != career_id]
    save_db(db)
    flash("Career deleted.", "success")
    return redirect(url_for("admin_careers"))

@app.route("/admin/users")
@require_admin
def admin_users():
    db = load_db()
    users = list(db.get("profiles", {}).values())
    return render_template("admin/users.html", users=users)

@app.route("/admin/reports")
@require_admin
def admin_reports():
    db = load_db()
    users = list(db.get("profiles", {}).values())
    edu_counts = {}
    interest_counts = {}
    for u in users:
        edu = u.get("education_level", "unknown")
        edu_counts[edu] = edu_counts.get(edu, 0) + 1
        for i in (u.get("interests") or []):
            interest_counts[i] = interest_counts.get(i, 0) + 1
    return render_template("admin/reports.html", users_count=len(users),
                           edu_counts=edu_counts, interest_counts=interest_counts)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
