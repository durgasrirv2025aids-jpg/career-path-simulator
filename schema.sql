
-- ============================================================
-- CareerPath AI — Supabase Schema
-- Run this in your Supabase SQL Editor
-- ============================================================

-- 1. users_profile table
CREATE TABLE IF NOT EXISTS users_profile (
  id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
  username TEXT UNIQUE,
  full_name TEXT,
  education_level TEXT,
  interests TEXT[],
  skills TEXT[],
  skill_level TEXT DEFAULT 'beginner',
  work_environment TEXT,
  leadership_interest BOOLEAN DEFAULT FALSE,
  role TEXT DEFAULT 'user',
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. career_recommendations table
CREATE TABLE IF NOT EXISTS career_recommendations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users_profile(id) ON DELETE CASCADE,
  career_title TEXT,
  compatibility_score INT DEFAULT 0,
  description TEXT,
  required_skills TEXT[],
  missing_skills TEXT[],
  avg_salary_inr TEXT,
  growth_potential TEXT,
  work_environment TEXT,
  roadmap TEXT[],
  rank INT DEFAULT 1,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. saved_careers table
CREATE TABLE IF NOT EXISTS saved_careers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users_profile(id) ON DELETE CASCADE,
  career_title TEXT,
  compatibility_score INT DEFAULT 0,
  avg_salary_inr TEXT,
  growth_potential TEXT,
  saved_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. admin_careers table
CREATE TABLE IF NOT EXISTS admin_careers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  career_title TEXT NOT NULL,
  description TEXT,
  required_skills TEXT[],
  min_education TEXT DEFAULT 'undergraduate',
  work_environment TEXT[],
  growth_potential TEXT DEFAULT 'Medium',
  avg_salary_inr TEXT,
  roadmap TEXT[],
  interest_tags TEXT[],
  leadership_required BOOLEAN DEFAULT FALSE,
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================================
-- Row Level Security (RLS)
-- ============================================================

ALTER TABLE users_profile ENABLE ROW LEVEL SECURITY;
ALTER TABLE career_recommendations ENABLE ROW LEVEL SECURITY;
ALTER TABLE saved_careers ENABLE ROW LEVEL SECURITY;
ALTER TABLE admin_careers ENABLE ROW LEVEL SECURITY;

-- users_profile policies
CREATE POLICY "Users can view own profile" ON users_profile FOR SELECT USING (auth.uid() = id);
CREATE POLICY "Users can update own profile" ON users_profile FOR UPDATE USING (auth.uid() = id);
CREATE POLICY "Users can insert own profile" ON users_profile FOR INSERT WITH CHECK (auth.uid() = id);
CREATE POLICY "Admins can view all profiles" ON users_profile FOR SELECT USING (
  EXISTS (SELECT 1 FROM users_profile WHERE id = auth.uid() AND role = 'admin')
);

-- career_recommendations policies
CREATE POLICY "Users can manage own recommendations" ON career_recommendations FOR ALL USING (auth.uid() = user_id);

-- saved_careers policies
CREATE POLICY "Users can manage own saved careers" ON saved_careers FOR ALL USING (auth.uid() = user_id);

-- admin_careers policies (public read, admin write)
CREATE POLICY "Anyone can read active careers" ON admin_careers FOR SELECT USING (is_active = TRUE);
CREATE POLICY "Admins can manage careers" ON admin_careers FOR ALL USING (
  EXISTS (SELECT 1 FROM users_profile WHERE id = auth.uid() AND role = 'admin')
);

-- ============================================================
-- Service Role bypass (for Flask backend using service key)
-- ============================================================
-- If using anon key, the above policies apply.
-- If using service_role key in Flask, RLS is bypassed automatically.
-- Recommended: Use service_role key in your .env for the Flask backend.
