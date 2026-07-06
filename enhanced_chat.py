# Enhanced Chat Response System for CareerPath AI
# Provides ChatGPT-like conversational responses and comprehensive career guidance

from career_data import CAREERS, INTEREST_OPTIONS

def detect_interests(msg):
    """Detect potential career interests from user message"""
    msg_lower = msg.lower()
    
    # Keyword to interest mapping
    interest_keywords = {
        'Technology': ['programming', 'coding', 'computer', 'software', 'tech', 'ai', 'machine learning', 'data', 'web', 'app', 'game'],
        'Business': ['business', 'entrepreneur', 'startup', 'company', 'marketing', 'sales', 'management', 'finance', 'money'],
        'Healthcare': ['doctor', 'medical', 'health', 'hospital', 'nurse', 'patient', 'biology', 'chemistry', 'helping people', 'care'],
        'Creative Arts': ['art', 'design', 'drawing', 'painting', 'music', 'creative', 'photography', 'film', 'movie', 'cinema'],
        'Engineering': ['engineer', 'engineering', 'mechanical', 'electrical', 'civil', 'math', 'physics', 'build', 'construct'],
        'Government Jobs': ['government', 'civil service', 'ias', 'ips', 'upsc', 'public', 'administration'],
        'Finance': ['finance', 'bank', 'investment', 'stock', 'money', 'accounting', 'financial'],
        'Education': ['teacher', 'education', 'school', 'learn', 'teach', 'student', 'professor', 'children', 'kids', 'teaching'],
        'Science & Research': ['science', 'research', 'lab', 'experiment', 'study', 'analysis', 'chemistry', 'physics'],
        'Entrepreneurship': ['startup', 'business', 'entrepreneur', 'own business', 'company'],
        'Law': ['law', 'legal', 'court', 'justice', 'lawyer', 'advocate'],
        'Media & Communication': ['media', 'communication', 'journalism', 'writing', 'content', 'social media', 'news'],
        'Sports & Fitness': ['sports', 'football', 'cricket', 'game', 'fitness', 'exercise', 'athlete', 'coach'],
        'Hospitality & Tourism': ['travel', 'tourism', 'hotel', 'hospitality', 'restaurant', 'food'],
        'Aviation': ['pilot', 'aviation', 'flight', 'airplane', 'airport'],
        'Architecture & Real Estate': ['architecture', 'building', 'design', 'real estate', 'construction'],
        'Agriculture': ['farm', 'agriculture', 'farming', 'crop', 'animal'],
        'Social Sciences': ['psychology', 'sociology', 'social', 'human', 'behavior']
    }
    
    detected = []
    for interest, keywords in interest_keywords.items():
        if any(keyword in msg_lower for keyword in keywords):
            detected.append(interest)
    
    return detected[:3]  # Return top 3 matches

def suggest_careers_based_on_interests(interests):
    """Suggest careers based on detected interests"""
    suggestions = []
    for career in CAREERS:
        if career.get('is_active', True):
            career_interests = career.get('interest_tags', [])
            if any(interest in career_interests for interest in interests):
                suggestions.append({
                    'title': career['career_title'],
                    'description': career['description'][:100] + '...',
                    'salary': career['avg_salary_inr']
                })
    return suggestions[:3]  # Return top 3 suggestions

def get_enhanced_chat_reply(msg):
    """
    Enhanced chat response function that handles:
    - Conversational interactions (thank you, hello, etc.)
    - Comprehensive career guidance
    - Natural, human-like responses
    """
    msg = msg.lower().strip()
    
    # Conversational responses
    if any(word in msg for word in ["thank you", "thanks", "thx", "appreciate", "helpful"]):
        return " You're very welcome! I'm glad I could help you with your career journey. Remember, I'm here whenever you need guidance on careers, skills, salaries, or any professional development questions. Feel free to ask me anything! What would you like to explore next?"
    
    if any(word in msg for word in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        return f" Hello! I'm CareerBot, your AI career advisor. I'm here to help you navigate your professional journey in the Indian job market. Whether you're a student, fresher, or looking to switch careers, I can provide personalized guidance. What career topic interests you today?"
    
    if any(word in msg for word in ["bye", "goodbye", "see you", "exit"]):
        return " Goodbye! Remember to keep working towards your career goals. Feel free to come back anytime you need career advice. Best of luck on your professional journey! "
    
    if any(word in msg for word in ["how are you", "how do you do"]):
        return " I'm doing great, thanks for asking! I'm always ready and excited to help students and professionals like you with career guidance. There's nothing more rewarding than helping someone find their perfect career path. What career question can I help you with today?"
    
    if any(word in msg for word in ["what can you do", "help", "features", "capabilities"]):
        return " I'm your AI career advisor specializing in the Indian job market! Here's how I can help you:\n\n Career Guidance:\n Detailed career paths for 300+ professions\n Education requirements and roadmap\n Skill development strategies\n\n Salary Information:\n Accurate salary ranges in Indian Rupees\n Growth potential and negotiation tips\n City-wise salary comparisons\n\n Learning Resources:\n Course recommendations and certifications\n Study materials and platforms\n Interview preparation tips\n\n Industry Insights:\n Top companies and hiring trends\n Future growth prospects\n Work culture and environment\n\n Just ask me anything about careers, skills, or professional development!"
    
    # Career-specific comprehensive responses
    if any(word in msg for word in ["ias", "upsc", "civil service", "government"]):
        return " IAS Officer Career Path:\n\n Steps to become IAS:\n1. Complete graduation in any subject (Arts/Science/Commerce)\n2. Start UPSC preparation (2-3 years recommended)\n3. Clear UPSC Prelims (objective exam)\n4. Clear UPSC Mains (subjective exam)\n5. Clear UPSC Interview (personality test)\n6. Join LBSNAA training in Mussoorie\n\n Salary Structure:\n- Junior Scale: 56,100 - 1,77,500/month\n- Senior Scale: 67,700 - 2,08,700/month\n- District Magistrate: 78,800 - 2,25,000/month\n\n Key Subjects:\n History, Geography, Polity, Economics, Current Affairs\n\n Recommended Books:\n- NCERT (Class 6-12)\n- Laxmikanth (Polity)\n- Spectrum (Modern History)\n\n Success Rate: Only 0.2% candidates clear all stages!\n\n Would you like specific guidance on any of these steps?"
    
    if any(word in msg for word in ["data scientist", "data science", "ml", "machine learning"]):
        return " Data Scientist Career Guide:\n\n Educational Path:\n1. Bachelor's in Computer Science/Statistics/Mathematics\n2. Master's (optional but recommended)\n3. Online certifications from Google/AWS/Microsoft\n\n Technical Skills Required:\n Programming: Python (Pandas, NumPy, Scikit-learn)\n Statistics: Probability, Hypothesis Testing, Regression\n Machine Learning: Supervised/Unsupervised Learning\n Databases: SQL, NoSQL\n Visualization: Tableau, Power BI, Matplotlib\n\n Career Progression:\n- Junior Data Scientist: 6-8 LPA\n- Data Scientist: 10-15 LPA\n- Senior Data Scientist: 18-25 LPA\n- Lead Data Scientist: 25-35 LPA\n\n Top Companies: Google, Microsoft, Amazon, Flipkart, Swiggy\n\n Learning Resources:\n- Coursera: Andrew Ng's ML Course\n- Kaggle: Practice competitions\n- GitHub: Build portfolio projects\n\n What aspect of data science would you like to explore further?"
    
    if any(word in msg for word in ["software", "developer", "programmer", "coding", "python"]):
        return " Software Developer Career Roadmap:\n\n Technical Foundation:\n1. Learn programming fundamentals (Python/JavaScript)\n2. Master Data Structures & Algorithms\n3. Study Database Management (SQL)\n4. Learn Frameworks (React/Django/Node.js)\n5. Practice Git & GitHub\n\n Career Levels:\n- Fresher: 3-6 LPA\n- 2-3 years: 8-12 LPA\n- 5+ years: 15-25 LPA\n- Senior/Lead: 25-40 LPA\n- Architect: 40-60 LPA\n\n Top Tech Stack:\n Frontend: React, Angular, Vue.js\n Backend: Node.js, Django, Spring Boot\n Mobile: React Native, Flutter\n Cloud: AWS, Azure, GCP\n\n Companies Hiring:\n FAANG (Facebook, Amazon, Apple, Netflix, Google)\n Product-based startups\n Service companies (TCS, Infosys, Wipro)\n\n Would you like guidance on any specific programming language or technology?"
    
    if any(word in msg for word in ["cybersecurity", "security", "hacking", "ethical"]):
        return " Cybersecurity Career Path:\n\n Required Skills:\n Networking: TCP/IP, OSI Model, Firewalls\n Security Tools: Wireshark, Metasploit, Burp Suite\n Programming: Python, Bash, PowerShell\n Cloud Security: AWS Security, Azure Security\n Compliance: ISO 27001, GDPR, HIPAA\n\n Certifications Path:\n1. CompTIA Security+ (Entry level)\n2. CEH (Certified Ethical Hacker)\n3. CISSP (Advanced level)\n4. OSCP (Practical hacking)\n\n Job Roles:\n- Security Analyst: 5-8 LPA\n- Penetration Tester: 8-15 LPA\n- Security Consultant: 12-25 LPA\n- Security Architect: 20-40 LPA\n\n Growing Demand: 30% increase in cybersecurity jobs in India\n\n Practice Platforms: TryHackMe, HackTheBox, CTF challenges\n\n What specific area of cybersecurity interests you most?"
    
    if any(word in msg for word in ["salary", "pay", "earn", "income", "money"]):
        return " Salary Guide for Indian Professionals (2024):\n\n Technology Sector:\n Software Developer: 4-40 LPA\n Data Scientist: 6-35 LPA\n AI/ML Engineer: 8-50 LPA\n DevOps Engineer: 7-30 LPA\n UI/UX Designer: 4-25 LPA\n\n Healthcare Sector:\n Doctor (MBBS+PG): 12-60 LPA\n Nurse: 3-8 LPA\n Medical Representative: 4-8 LPA\n\n Finance Sector:\n Investment Banker: 15-60 LPA\n Financial Analyst: 6-20 LPA\n CA (Chartered Accountant): 8-40 LPA\n\n Government Sector:\n IAS Officer: 6-25 LPA\n IPS Officer: 6-25 LPA\n Bank PO: 8-15 LPA\n\n Factors affecting salary:\n- City (Mumbai/Bangalore pay 30-40% more)\n- Company type (MNC vs Startup)\n- Experience level\n- Specialization\n\n Which industry's salary structure would you like to know more about?"
    
    if any(word in msg for word in ["design", "ux", "ui", "graphic"]):
        return " UI/UX Designer Career Guide:\n\n Essential Skills:\n Design Tools: Figma, Adobe XD, Sketch\n UX Principles: User Research, Wireframing, Prototyping\n Visual Design: Typography, Color Theory, Layout\n Technical: HTML/CSS basics, React knowledge\n\n Career Path:\n1. Learn design fundamentals (2-3 months)\n2. Master Figma (industry standard)\n3. Build 3-5 portfolio case studies\n4. Get internships at startups\n5. Apply for full-time roles\n\n Salary Range:\n- Junior Designer: 4-8 LPA\n- Mid-level Designer: 8-15 LPA\n- Senior Designer: 15-25 LPA\n- Design Lead: 25-40 LPA\n\n Top Companies:\n Product: Google, Microsoft, Adobe\n Startups: Swiggy, Zomato, Paytm\n Agencies: Landor, Ogilvy, Dentsu\n\n Learning Resources:\n Google UX Design Certificate (Coursera)\n Nielsen Norman Group articles\n Dribbble for inspiration\n\n Would you like help building your design portfolio?"
    
    if any(word in msg for word in ["doctor", "mbbs", "medical", "medicine", "neet"]):
        return " Doctor (MBBS) Career Path:\n\n Educational Journey:\n1. NEET UG preparation (score 600+ for good colleges)\n2. MBBS degree (5.5 years including internship)\n3. NEET PG for specialization (3 years)\n4. Super-specialization (DM/MCh, 3 years)\n\n Total Education Time: 11-12 years\n\n Top Medical Colleges:\n AIIMS (Delhi, Jodhpur, Rishikesh)\n JIPMER (Puducherry)\n CMC Vellore\n AFMC Pune\n\n Specialization Options:\n Surgery: 25-60 LPA\n Medicine: 20-50 LPA\n Radiology: 18-40 LPA\n Pediatrics: 15-35 LPA\n\n Career Options:\n Government Hospitals: 8-15 LPA\n Private Hospitals: 15-60 LPA\n Private Practice: 20-100 LPA\n\n NEET Statistics:\n 15 lakh candidates appear, 80k seats available\n Competition ratio: 187:1\n\n What medical specialty interests you most?"
    
    # Conversational responses
    if any(word in msg for word in ["thank you", "thanks", "thx", "appreciate", "helpful"]):
        return " You're very welcome! I'm glad I could help you with your career journey. Remember, I'm here whenever you need guidance on careers, skills, salaries, or any professional development questions. Feel free to ask me anything! What would you like to explore next?"
    
    if any(word in msg for word in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        return f" Hello! I'm CareerBot, your AI career advisor. I'm here to help you navigate your professional journey in the Indian job market. Whether you're a student, fresher, or looking to switch careers, I can provide personalized guidance. What career topic interests you today?"
    
    if any(word in msg for word in ["bye", "goodbye", "see you", "exit"]):
        return " Goodbye! Remember to keep working towards your career goals. Feel free to come back anytime you need career advice. Best of luck on your professional journey! "
    
    if any(word in msg for word in ["how are you", "how do you do"]):
        return " I'm doing great, thanks for asking! I'm always ready and excited to help students and professionals like you with career guidance. There's nothing more rewarding than helping someone find their perfect career path. What career question can I help you with today?"
    
    if any(word in msg for word in ["what can you do", "help", "features", "capabilities"]):
        return " I'm your AI career advisor specializing in the Indian job market! Here's how I can help you:\n\n Career Guidance:\n Detailed career paths for 300+ professions\n Education requirements and roadmap\n Skill development strategies\n\n Salary Information:\n Accurate salary ranges in Indian Rupees\n Growth potential and negotiation tips\n City-wise salary comparisons\n\n Learning Resources:\n Course recommendations and certifications\n Study materials and platforms\n Interview preparation tips\n\n Industry Insights:\n Top companies and hiring trends\n Future growth prospects\n Work culture and environment\n\n Just ask me anything about careers, skills, or professional development!"
    
    # Career-specific comprehensive responses
    if any(word in msg for word in ["ias", "upsc", "civil service", "government"]):
        return " IAS Officer Career Path:\n\n Steps to become IAS:\n1. Complete graduation in any subject (Arts/Science/Commerce)\n2. Start UPSC preparation (2-3 years recommended)\n3. Clear UPSC Prelims (objective exam)\n4. Clear UPSC Mains (subjective exam)\n5. Clear UPSC Interview (personality test)\n6. Join LBSNAA training in Mussoorie\n\n Salary Structure:\n- Junior Scale: 56,100 - 1,77,500/month\n- Senior Scale: 67,700 - 2,08,700/month\n- District Magistrate: 78,800 - 2,25,000/month\n\n Key Subjects:\n History, Geography, Polity, Economics, Current Affairs\n\n Recommended Books:\n- NCERT (Class 6-12)\n- Laxmikanth (Polity)\n- Spectrum (Modern History)\n\n Success Rate: Only 0.2% candidates clear all stages!\n\n Would you like specific guidance on any of these steps?"
    
    if any(word in msg for word in ["data scientist", "data science", "ml", "machine learning"]):
        return " Data Scientist Career Guide:\n\n Educational Path:\n1. Bachelor's in Computer Science/Statistics/Mathematics\n2. Master's (optional but recommended)\n3. Online certifications from Google/AWS/Microsoft\n\n Technical Skills Required:\n Programming: Python (Pandas, NumPy, Scikit-learn)\n Statistics: Probability, Hypothesis Testing, Regression\n Machine Learning: Supervised/Unsupervised Learning\n Databases: SQL, NoSQL\n Visualization: Tableau, Power BI, Matplotlib\n\n Career Progression:\n- Junior Data Scientist: 6-8 LPA\n- Data Scientist: 10-15 LPA\n- Senior Data Scientist: 18-25 LPA\n- Lead Data Scientist: 25-35 LPA\n\n Top Companies: Google, Microsoft, Amazon, Flipkart, Swiggy\n\n Learning Resources:\n- Coursera: Andrew Ng's ML Course\n- Kaggle: Practice competitions\n- GitHub: Build portfolio projects\n\n What aspect of data science would you like to explore further?"
    
    if any(word in msg for word in ["software", "developer", "programmer", "coding", "python"]):
        return " Software Developer Career Roadmap:\n\n Technical Foundation:\n1. Learn programming fundamentals (Python/JavaScript)\n2. Master Data Structures & Algorithms\n3. Study Database Management (SQL)\n4. Learn Frameworks (React/Django/Node.js)\n5. Practice Git & GitHub\n\n Career Levels:\n- Fresher: 3-6 LPA\n- 2-3 years: 8-12 LPA\n- 5+ years: 15-25 LPA\n- Senior/Lead: 25-40 LPA\n- Architect: 40-60 LPA\n\n Top Tech Stack:\n Frontend: React, Angular, Vue.js\n Backend: Node.js, Django, Spring Boot\n Mobile: React Native, Flutter\n Cloud: AWS, Azure, GCP\n\n Companies Hiring:\n FAANG (Facebook, Amazon, Apple, Netflix, Google)\n Product-based startups\n Service companies (TCS, Infosys, Wipro)\n\n Would you like guidance on any specific programming language or technology?"
    
    if any(word in msg for word in ["cybersecurity", "security", "hacking", "ethical"]):
        return " Cybersecurity Career Path:\n\n Required Skills:\n Networking: TCP/IP, OSI Model, Firewalls\n Security Tools: Wireshark, Metasploit, Burp Suite\n Programming: Python, Bash, PowerShell\n Cloud Security: AWS Security, Azure Security\n Compliance: ISO 27001, GDPR, HIPAA\n\n Certifications Path:\n1. CompTIA Security+ (Entry level)\n2. CEH (Certified Ethical Hacker)\n3. CISSP (Advanced level)\n4. OSCP (Practical hacking)\n\n Job Roles:\n- Security Analyst: 5-8 LPA\n- Penetration Tester: 8-15 LPA\n- Security Consultant: 12-25 LPA\n- Security Architect: 20-40 LPA\n\n Growing Demand: 30% increase in cybersecurity jobs in India\n\n Practice Platforms: TryHackMe, HackTheBox, CTF challenges\n\n What specific area of cybersecurity interests you most?"
    
    if any(word in msg for word in ["salary", "pay", "earn", "income", "money"]):
        return " Salary Guide for Indian Professionals (2024):\n\n Technology Sector:\n Software Developer: 4-40 LPA\n Data Scientist: 6-35 LPA\n AI/ML Engineer: 8-50 LPA\n DevOps Engineer: 7-30 LPA\n UI/UX Designer: 4-25 LPA\n\n Healthcare Sector:\n Doctor (MBBS+PG): 12-60 LPA\n Nurse: 3-8 LPA\n Medical Representative: 4-8 LPA\n\n Finance Sector:\n Investment Banker: 15-60 LPA\n Financial Analyst: 6-20 LPA\n CA (Chartered Accountant): 8-40 LPA\n\n Government Sector:\n IAS Officer: 6-25 LPA\n IPS Officer: 6-25 LPA\n Bank PO: 8-15 LPA\n\n Factors affecting salary:\n- City (Mumbai/Bangalore pay 30-40% more)\n- Company type (MNC vs Startup)\n- Experience level\n- Specialization\n\n Which industry's salary structure would you like to know more about?"
    
    if any(word in msg for word in ["design", "ux", "ui", "graphic"]):
        return " UI/UX Designer Career Guide:\n\n Essential Skills:\n Design Tools: Figma, Adobe XD, Sketch\n UX Principles: User Research, Wireframing, Prototyping\n Visual Design: Typography, Color Theory, Layout\n Technical: HTML/CSS basics, React knowledge\n\n Career Path:\n1. Learn design fundamentals (2-3 months)\n2. Master Figma (industry standard)\n3. Build 3-5 portfolio case studies\n4. Get internships at startups\n5. Apply for full-time roles\n\n Salary Range:\n- Junior Designer: 4-8 LPA\n- Mid-level Designer: 8-15 LPA\n- Senior Designer: 15-25 LPA\n- Design Lead: 25-40 LPA\n\n Top Companies:\n Product: Google, Microsoft, Adobe\n Startups: Swiggy, Zomato, Paytm\n Agencies: Landor, Ogilvy, Dentsu\n\n Learning Resources:\n Google UX Design Certificate (Coursera)\n Nielsen Norman Group articles\n Dribbble for inspiration\n\n Would you like help building your design portfolio?"
    
    if any(word in msg for word in ["doctor", "mbbs", "medical", "medicine", "neet"]):
        return " Doctor (MBBS) Career Path:\n\n Educational Journey:\n1. NEET UG preparation (score 600+ for good colleges)\n2. MBBS degree (5.5 years including internship)\n3. NEET PG for specialization (3 years)\n4. Super-specialization (DM/MCh, 3 years)\n\n Total Education Time: 11-12 years\n\n Top Medical Colleges:\n AIIMS (Delhi, Jodhpur, Rishikesh)\n JIPMER (Puducherry)\n CMC Vellore\n AFMC Pune\n\n Specialization Options:\n Surgery: 25-60 LPA\n Medicine: 20-50 LPA\n Radiology: 18-40 LPA\n Pediatrics: 15-35 LPA\n\n Career Options:\n Government Hospitals: 8-15 LPA\n Private Hospitals: 15-60 LPA\n Private Practice: 20-100 LPA\n\n NEET Statistics:\n 15 lakh candidates appear, 80k seats available\n Competition ratio: 187:1\n\n What medical specialty interests you most?"
    
    if any(word in msg for word in ["business", "mba", "entrepreneur", "startup"]):
        return " Business & Entrepreneurship Career Options:\n\n MBA Path:\n Entrance Exams: CAT/XAT/GMAT/CMAT\n Top Colleges: IIMs (A,B,C), XLRI, FMS, SPJIMR\n Average Package: 20-30 LPA (top colleges)\n ROI: 2-3 years to recover investment\n\n Entrepreneurship Path:\n1. Identify a problem in the market\n2. Build MVP (Minimum Viable Product)\n3. Get initial funding (bootstrapping/angel)\n4. Scale with venture capital\n5. Exit (IPO/acquisition)\n\n Startup Ecosystem in India:\n Funding: 25B+ USD invested annually\n Unicorns: 100+ companies valued at $1B+\n Hubs: Bangalore, Pune, Delhi-NCR, Mumbai\n\n Alternative Business Careers:\n Management Consultant: 15-40 LPA\n Investment Banking: 20-60 LPA\n Product Manager: 15-35 LPA\n Business Analyst: 8-20 LPA\n\n Key Skills:\n Leadership, Financial Analysis, Marketing Strategy, Networking\n\n Are you more interested in corporate careers or starting your own venture?"
    
    if any(word in msg for word in ["fresher", "beginner", "no experience", "just graduated", "new"]):
        return " Career Guide for Fresh Graduates:\n\n Top Career Options for Freshers:\n\n 1. Software Developer\n Requirements: Learn Python/JavaScript, build 2-3 projects\n Starting Salary: 3-6 LPA\n Growth Potential: High\n\n 2. Digital Marketing\n Requirements: Google certifications, social media skills\n Starting Salary: 2.5-5 LPA\n Growth Potential: Medium-High\n\n 3. Business Analyst\n Requirements: Excel, SQL, analytical thinking\n Starting Salary: 3-5 LPA\n Growth Potential: Medium\n\n 4. Content Creator\n Requirements: Writing/video skills, consistency\n Starting Salary: 2-4 LPA (can grow to 20+ LPA)\n Growth Potential: Variable\n\n 5. UI/UX Designer\n Requirements: Figma skills, portfolio\n Starting Salary: 3-5 LPA\n Growth Potential: High\n\n Job Search Strategy:\n1. Build strong LinkedIn profile\n2. Apply to 50+ jobs daily\n3. Network with alumni and professionals\n4. Prepare for technical interviews\n5. Negotiate salary confidently\n\n Success Rate: 60-70% placement in good colleges\n\n What's your educational background? I can give more personalized advice!"
    
    if any(word in msg for word in ["tech", "technology", "it", "computer"]):
        return " Technology Career Landscape in India:\n\n High-Demand Tech Roles:\n\n 1. AI/ML Engineer\n Skills: Python, TensorFlow, Deep Learning\n Salary: 8-50 LPA\n Future Growth: 40% annual growth\n\n 2. Cloud Engineer\n Skills: AWS/Azure, DevOps, Kubernetes\n Salary: 7-35 LPA\n Future Growth: 35% annual growth\n\n 3. Cybersecurity Analyst\n Skills: Network Security, Penetration Testing\n Salary: 6-30 LPA\n Future Growth: 30% annual growth\n\n 4. Full Stack Developer\n Skills: MERN/MEAN stack, databases\n Salary: 5-25 LPA\n Future Growth: 25% annual growth\n\n 5. Data Engineer\n Skills: Big Data, ETL, Data Warehousing\n Salary: 6-28 LPA\n Future Growth: 30% annual growth\n\n Top Tech Hubs:\n Bangalore: Silicon Valley of India\n Hyderabad: Pharma & Tech hub\n Pune: Manufacturing & IT\n Delhi-NCR: Startup ecosystem\n\n Major Employers:\n MNCs: Google, Microsoft, Amazon, Meta\n Indian Giants: TCS, Infosys, Wipro, HCL\n Startups: Flipkart, Swiggy, Paytm, Ola\n\n Learning Resources:\n NPTEL (IIT courses)\n Coursera/Udemy\n FreeCodeCamp\n LeetCode/HackerRank\n\n Which technology area excites you most?"
    
    # Skill development responses
    if any(word in msg for word in ["skills", "learn", "course", "education"]):
        return " Skill Development Guide:\n\n Technical Skills (High Demand):\n Programming: Python, JavaScript, Java\n Cloud: AWS, Azure, GCP\n Data Science: SQL, Tableau, Power BI\n AI/ML: TensorFlow, PyTorch, Scikit-learn\n\n Soft Skills (Essential):\n Communication: Written & verbal\n Problem-solving: Analytical thinking\n Leadership: Team management\n Adaptability: Learning agility\n\n Learning Platforms:\n Free: NPTEL, Coursera (audit), YouTube\n Paid: Coursera, Udemy, edX, LinkedIn Learning\n\n Certification Strategy:\n1. Start with free certifications\n2. Get 1-2 paid certifications per year\n3. Focus on job-relevant skills\n4. Build practical projects\n\n Time Investment:\n 1-2 hours daily = 365-730 hours/year\n Consistent learning beats intensive cramming\n\n What specific skill would you like to develop?"
    
    if any(word in msg for word in ["interview", "job", "placement", "campus"]):
        return " Interview & Job Placement Guide:\n\n Technical Interview Preparation:\n1. Data Structures & Algorithms (LeetCode)\n2. System Design (for experienced roles)\n3. Domain-specific knowledge\n4. Coding challenges (HackerRank)\n\n Behavioral Questions:\n 'Tell me about yourself'\n 'Why this company?'\n 'Strengths & weaknesses'\n 'Career goals'\n\n Resume Building:\n1. One-page format\n2. Quantify achievements\n3. Use action verbs\n4. Tailor to job description\n5. Include GitHub/LinkedIn links\n\n Placement Statistics:\n Tier-1 Colleges: 80-95% placement\n Average Package: 8-25 LPA\n Top Recruiters: FAANG, Product Companies\n\n Interview Tips:\n Research company thoroughly\n Prepare 2-3 questions for interviewer\n Follow up with thank-you email\n Negotiate salary professionally\n\n Do you have a specific interview coming up?"
    
    # General question handling
    if "?" in msg:
        detected_interests = detect_interests(msg)
        if detected_interests:
            suggestions = suggest_careers_based_on_interests(detected_interests)
            if suggestions:
                response = f" That's a great question! Based on what you've mentioned, I can see some potential career interests in {', '.join(detected_interests)}. Let me suggest some career paths that might align with your interests:\n\n"
                for i, career in enumerate(suggestions, 1):
                    response += f"{i}. **{career['title']}**\n   {career['description']}\n   💰 Salary: {career['salary']}\n\n"
                response += f"Would you like to know more about any of these careers? Or tell me more about your background so I can give more personalized recommendations!"
                return response
        
        return f" That's an interesting question! While I'm specialized in career and professional development advice, I can certainly help you think about how this relates to your career journey. \n\nRegarding '{msg}', here are some career-related insights:\n\n• Many professionals face similar questions in their careers\n• Consider how this topic might impact job opportunities or skill development\n• I can provide guidance on related career paths or learning resources\n\nI'm here to help with:\n- Career planning and job search strategies\n- Skill development and certifications\n- Salary expectations and growth potential\n- Interview preparation and resume building\n- Education and training recommendations\n\nWhat specific career goal are you working towards? I'd love to provide tailored advice!"
    
    # General conversational responses for non-questions
    if len(msg.split()) < 5:  # Short messages
        return f" I understand you're saying '{msg}'. That's great! I'm here to support your career development journey. Whether you're exploring new career paths, building skills, or planning your next move, I can provide personalized guidance based on the Indian job market.\n\nWhat career topic would you like to discuss today? I'm ready to help!"
    
    # Interactive response for longer messages - detect interests and suggest careers
    detected_interests = detect_interests(msg)
    if detected_interests:
        suggestions = suggest_careers_based_on_interests(detected_interests)
        if suggestions:
            response = f" Thanks for sharing that! I noticed you mentioned topics related to {', '.join(detected_interests)}. That's really interesting! Based on what you've shared, here are some career paths that might suit someone with these interests:\n\n"
            for i, career in enumerate(suggestions, 1):
                response += f"{i}. **{career['title']}**\n   {career['description']}\n   💰 Salary: {career['salary']}\n\n"
            response += f"This is just a starting point based on your interests. To give you more accurate recommendations, could you tell me:\n• What's your current education level?\n• Do you have any work experience?\n• What are your career goals?\n\nOr would you like detailed information about any of these careers?"
            return response
    
    # Default comprehensive response for any input
    return f" Thanks for sharing that with me! I'm CareerBot, your AI career advisor, and I'm here to help with any aspect of your professional development. \n\nWhile '{msg}' is an interesting topic, let me help you connect this to career guidance. I specialize in providing personalized career advice for the Indian job market.\n\nTo give you the most relevant guidance, I'd love to know more about you:\n• What are your interests or hobbies?\n• What's your educational background?\n• Are you a student, fresher, or looking to switch careers?\n• What industry or field interests you?\n\nOr if you have a specific career question, feel free to ask! I'm here to help you navigate your professional journey."
