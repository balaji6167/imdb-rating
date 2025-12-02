import inquirer
from apscheduler.schedulers.blocking import BlockingScheduler

print("✅ Both libraries imported successfully!")

# Ask for user input using inquirer
questions = [inquirer.Text('name', message="What's your name?")]
answers = inquirer.prompt(questions)
print(f"Hello, {answers['name']}!")

# Schedule a simple task
def greet():
    print("This message repeats every 5 seconds!")

scheduler = BlockingScheduler()
scheduler.add_job(greet, 'interval', seconds=5)
print("⏳ Scheduler started...")
scheduler.start()
