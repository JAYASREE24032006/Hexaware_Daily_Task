from datetime import datetime, timezone
from pymongo.errors import DuplicateKeyError


class ActivityRepository:
    def __init__(self, client):
        self.collection = client["LearningDB"]["activity_logs"]

    def create_indexes(self):
        self.collection.create_index("activity_id", unique=True)
        self.collection.create_index("created_at", expireAfterSeconds=86400)

    def add_activity(self, activity_id, learner_id, action):
        document = dict(activity_id=activity_id, learner_id=learner_id,
                        action=action,
                        created_at=datetime.now(timezone.utc))
        try:
            self.collection.insert_one(document)
            return "Activity inserted"
        except DuplicateKeyError:
            return "Duplicate activity ID rejected"
