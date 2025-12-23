import json
from datetime import datetime

def make_resume_bullets(profile, job):
    reqs = job.get("requirements", [])[:5]
    bullets = []
    for r in reqs:
        bullets.append(f"- Applied {profile.get('skill','core')} to {r}, delivering {profile.get('impact','measurable improvements')}.")
    bullets.append(f"- {profile.get('years',3)}+ years in {profile.get('domain','relevant domain')}, aligned to {job.get('role','target role')}.")
    return bullets

def make_summary(profile, job):
    return (
        f"Data-driven professional with {profile.get('years',3)}+ years in {profile.get('domain','tech')}, "
        f"skilled in {profile.get('skill','Python')}. Strong fit for {job.get('role','the role')}, "
        f"matching {', '.join(job.get('requirements', [])[:3])}."
    )

def make_cover_letter(profile, job, company, tone="professional"):
    hm = job.get("hiring_manager", "Hiring Manager")
    return f"""Dear {hm},

I’m applying for the {job.get('role','role')} at {company}. With {profile.get('years',3)}+ years in {profile.get('domain','tech')},
I have {profile.get('impact','delivered measurable outcomes')} and align with {', '.join(job.get('requirements', [])[:3])}.
I’d love to contribute and deliver quick wins in month one.

Regards,
{profile.get('name','Your Name')}
(Tone: {tone})
""".strip()

def make_emails(company, contact_name):
    return {
        "outreach": f"Subject: Quick win for {company}\nHi {contact_name}, I help teams deliver measurable ROI fast. Open to a 10-min chat?",
        "follow_up": f"Subject: Following up\nHi {contact_name}, sharing a concise plan to hit goals at {company}. Thoughts?",
        "thank_you": f"Subject: Thank you\nHi {contact_name}, appreciate the discussion. Here’s a summary + next steps."
    }

def main():
    # ✅ Read input JSON directly
    with open("input_example.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    profile = data["profile"]
    job = data["job_desc"]
    company = data.get("company", "the company")
    tone = data.get("tone", "professional")
    contact = data.get("contact_name", "Team")

    output = {
        "timestamp": datetime.utcnow().isoformat(),
        "resume_bullets": make_resume_bullets(profile, job),
        "ats_summary": make_summary(profile, job),
        "cover_letter": make_cover_letter(profile, job, company, tone),
        "emails": make_emails(company, contact)
    }

    # ✅ Write output JSON directly
    with open("demo_output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()