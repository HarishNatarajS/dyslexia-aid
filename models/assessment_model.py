from extensions import db

class Assessment(db.Model):
    __tablename__ = "assessments"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    reading_score = db.Column(db.Float)
    speech_score = db.Column(db.Float)
    writing_score = db.Column(db.Float)
