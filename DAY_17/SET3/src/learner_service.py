from src.learner_dao import LearnerDAO


class LearnerService:
    def __init__(self, repository):
        self.dao = LearnerDAO()
        self.repository = repository

    def get_learner_details(self, learner_id):
        return {
            "progress": self.dao.get_progress(learner_id),
            "feedback": self.repository.get_feedback_by_learner(learner_id)
        }
