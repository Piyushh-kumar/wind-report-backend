from report_generator import process_wind_assessment

pdf = process_wind_assessment("you@example.com", "19.057604, 72.849197")
print("Report saved as:", pdf)