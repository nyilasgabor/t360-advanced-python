def send_email(subject, body, to, cc=None):
    if cc is None:
        print(f"Sending email to: {to}")
    else:
        print(f"Sending email to: {to} with CC: {cc}")

send_email("Meeting Reminder", "Don't forget the meeting at 10 AM.", "recipient@example.com")
send_email("Project Update", "The project is on track.", "recipient@example.com", cc="somebody_else@example.com")