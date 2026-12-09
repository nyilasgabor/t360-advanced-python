def send_email(subject, body, to, cc=None):
    if cc is None:
        print(f"Sending email to: {to}")
    else:
        print(f"Sending email to: {to} with CC: {cc}")

send_email(to="recipient@example.com", subject="Meeting Reminder", body="Don't forget the meeting at 10 AM.")
send_email(subject="Project Update", body="The project is on track.", to="recipient@example.com", cc="somebody_else@example.com")