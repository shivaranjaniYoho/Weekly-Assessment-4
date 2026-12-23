
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

file_path = "documents/product_manual.pdf"

pdf = canvas.Canvas(file_path, pagesize=A4)

text = pdf.beginText(50, 780)
text.setFont("Helvetica", 12)

manual_content = [
    "ABC Software - Product Manual",
    "",
    "1. Login",
    "Users can log in using their registered email address and password.",
    "",
    "2. Password Reset",
    "Users can reset their password by clicking the Forgot Password option on the login page.",
    "",
    "3. Subscription Plans",
    "The software offers Basic, Standard, and Premium plans.",
    "",
    "4. Premium Plan",
    "The Premium plan includes unlimited projects and priority customer support.",
    "",
    "5. Support",
    "Customers can contact support through support@abcsoftware.com."
]

for line in manual_content:
    text.textLine(line)

pdf.drawText(text)
pdf.save()

print("Product manual PDF created successfully!")
