"""
Creates data/podtest_handbook.pdf - a SAMPLE company handbook (made-up policies).
Because the policies in this handbook are made up, no LLM has seen them in training.
That is exactly why it is a perfect demo: the model can only answer
correctly if RAG gives it the right text.

Run once:  python data/create_sample_pdf.py
(A ready-made copy is already included.)
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "podtest_handbook.pdf")

SECTIONS = [
    ("1. Welcome to Podtest.in Lab",
     "Podtest.in Lab is a software company headquartered in Pune, India, with a "
     "second office in Bengaluru. We were founded in 2015 and build logistics "
     "planning software for mid-sized manufacturers. This handbook explains the "
     "policies that apply to every full-time employee. If anything in this "
     "document is unclear, please contact the People Team at people@podtest.in."),
    ("2. Working Hours and Remote Work",
     "Our core working hours are 11:00 to 16:00, Monday to Friday. Outside of "
     "core hours you may choose your own schedule as long as you complete your "
     "weekly hours. Podtest.in Lab follows a hybrid model: employees may work from "
     "home up to three days per week. Tuesday and Thursday are the two anchor "
     "days when everyone is expected to be in the office so that teams can meet "
     "in person. Managers may approve extra remote days for special situations."),
    ("3. Leave Policy",
     "Every employee receives 24 days of paid annual leave per calendar year. "
     "Unused leave can be carried over, but only up to 8 days into the next year. "
     "Sick leave is separate and consists of 10 days per year; a medical "
     "certificate is required if you are absent for more than 3 consecutive days. "
     "Primary caregivers receive 26 weeks of paid parental leave, and secondary "
     "caregivers receive 6 weeks. Leave requests should be submitted through the "
     "Podtest People Portal at least two weeks in advance for absences longer "
     "than five days."),
    ("4. Learning and Development Budget",
     "Podtest.in Lab believes in continuous learning. Each employee receives a "
     "learning budget of INR 60,000 per year. It can be spent on courses, "
     "certifications, books and conference tickets. Purchases above INR 20,000 "
     "need prior approval from your manager. Employees who attend an external "
     "conference are asked to give a 20 minute talk to their team afterwards, "
     "so that the knowledge is shared."),
    ("5. Equipment and Expenses",
     "New joiners receive a laptop of their choice, either a MacBook Pro or a "
     "ThinkPad. Laptops are refreshed every 3 years. A one-time home office "
     "allowance of INR 15,000 is paid to every new employee for a chair, desk or "
     "monitor. Business expense claims must be submitted within 30 days of the "
     "expense, with receipts attached, through the Expense module of the Podtest "
     "People Portal. Claims submitted after 30 days will not be reimbursed."),
    ("6. Health and Wellbeing",
     "All employees and their immediate family members are covered by group "
     "health insurance with a sum insured of INR 5,00,000. Podtest.in Lab also "
     "provides 6 free confidential counselling sessions per year through our "
     "wellbeing partner, MindBridge. The Pune office has a quiet room, and both "
     "offices offer free fruit and snacks every day. The annual health check-up "
     "is free for every employee above the age of 30."),
    ("7. Referrals and Hiring",
     "Podtest.in Lab rewards employees who help us hire great people. If someone "
     "you refer is hired and completes 6 months with the company, you receive a "
     "referral bonus of INR 50,000. The bonus is paid together with the salary "
     "of the following month. You cannot receive a referral bonus for members of "
     "your own team or for candidates reporting directly to you."),
    ("8. Resignation and Notice Period",
     "The standard notice period at Podtest.in Lab is 60 days for all employees. "
     "During probation the notice period is 15 days. Employees who are in the "
     "middle of a critical project may be asked to extend the notice period by "
     "up to 15 more days, with mutual agreement. All company equipment must be "
     "returned on the last working day, and the final settlement is paid within "
     "45 days after the last working day."),
]

styles = getSampleStyleSheet()
body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=11, leading=16)
doc = SimpleDocTemplate(OUT, pagesize=A4, title="Podtest.in Lab Employee Handbook")
story = [Paragraph("Podtest.in Lab Employee Handbook", styles["Title"]), Spacer(1, 14)]
for heading, text in SECTIONS:
    story.append(Paragraph(heading, styles["Heading2"]))
    story.append(Paragraph(text, body))
    story.append(Spacer(1, 10))
doc.build(story)
print("Created", OUT)
