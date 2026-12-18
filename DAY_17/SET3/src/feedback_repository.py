from pymongo.errors import ConnectionFailure
from src.mongo_connection import get_connection
from src.retry import retry


class FeedbackRepository:
    def __init__(self, client=None):
        self.client = client if client is not None else get_connection()
        self.collection = self.client["LearningDB"]["feedback"]

    def add_feedback(self, learner_id, name, rating, comment):
        if rating not in range(1, 6):
            raise ValueError("Rating must be 1 to 5")
        document = dict(learner_id=learner_id, name=name,
                        rating=rating, comment=comment)
        return self.collection.insert_one(document).inserted_id

    def find(self, criteria, projection=None):
        return retry(
            lambda: list(self.collection.find(criteria, projection)),
            ConnectionFailure, "Feedback read"
        )

    def get_all_feedback(self):
        return self.find({}, {"_id": 0})

    def get_feedback_by_learner(self, learner_id):
        return self.find({"learner_id": learner_id}, {"_id": 0})

    def get_high_ratings(self):
        return self.find({"rating": {"$gte": 4}},
                         {"_id": 0, "name": 1, "rating": 1})

    def update_feedback(self, feedback_id, rating, comment):
        if rating not in range(1, 6):
            raise ValueError("Rating must be 1 to 5")
        return self.collection.update_one(
            {"_id": feedback_id},
            {"$set": dict(rating=rating, comment=comment)}
        ).modified_count

    def delete_feedback(self, feedback_id):
        result = self.collection.delete_one({"_id": feedback_id})
        return result.deleted_count

    def close(self):
        self.client.close()
