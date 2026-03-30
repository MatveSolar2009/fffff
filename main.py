from flask import Flask, render_template
from data import db_session
from data.jobs import Jobs
from data.users import User

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'


def main():
    db_session.global_init("db/mars_explorer.db")
    app.run(port=8080, host='127.0.0.1')


@app.route("/")
def index():
    db_sess = db_session.create_session()
    jobs = db_sess.query(Jobs).all()
    
    jobs_data = []
    for job in jobs:
        user = db_sess.query(User).filter(User.id == job.team_leader).first()
        jobs_data.append({
            'id': job.id,
            'job': job.job,
            'team_leader': f"{user.surname} {user.name}" if user else "Unknown",
            'work_size': job.work_size,
            'collaborators': job.collaborators,
            'is_finished': job.is_finished
        })
    
    db_sess.close()
    return render_template("jobs.html", jobs=jobs_data)


if __name__ == '__main__':
    main()