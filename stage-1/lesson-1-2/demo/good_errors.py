"""Two ways to say no. Which one helps the model try again?"""
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
for style, message in [("bad ", "Error 500."), ("good", f"I don't know the day 'Thrusday'. Try one of: {', '.join(DAYS[:4])} ...")]:
    print(f"{style}: {message}")
