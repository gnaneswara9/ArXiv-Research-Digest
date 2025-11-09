from apscheduler.schedulers.background import BackgroundScheduler
from services.pipeline import process_papers

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(lambda: process_papers("cs.AI"), "interval", days=1)
    scheduler.start()
    print("Scheduler started — daily paper update task active.")
