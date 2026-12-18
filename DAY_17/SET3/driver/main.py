from uuid import uuid4
import pyodbc
from pymongo.errors import PyMongoError, ConnectionFailure
from src.feedback_repository import FeedbackRepository
from src.learner_service import LearnerService
from src.activity_repository import ActivityRepository
from src.concurrent_feedback import compare_loading
from src.retry import retry, DatabaseConnectionError


def retry_demo():
    def fail():
        raise ConnectionFailure("Simulated timeout")
    try:
        retry(fail, ConnectionFailure, "Demo connection")
    except DatabaseConnectionError as e:
        print(e)


def main():
    repo = None
    try:
        repo = FeedbackRepository()
        print("SET 3 - LEARNER FEEDBACK")
        first = repo.add_feedback(101, "Arun", 5, "Excellent")
        second = repo.add_feedback(102, "Kumar", 3, "Average")
        print("Feedback count:", len(repo.get_all_feedback()))
        print("Learner 101:", repo.get_feedback_by_learner(101))
        print("High ratings:", repo.get_high_ratings())
        print("Updated:", repo.update_feedback(second, 4, "Good"))
        print("Deleted:", repo.delete_feedback(second))

        print("\nSQL AND MONGODB COMBINED")
        try:
            details = LearnerService(repo).get_learner_details(101)
            for key, value in details.items():
                print(key, value)
        except (DatabaseConnectionError, pyodbc.Error):
            print("SQL Server connection or query failed")

        print("\nACTIVITY INDEXES")
        activity = ActivityRepository(repo.client)
        activity.create_indexes()
        key = str(uuid4())
        print(activity.add_activity(key, 101, "LOGIN"))
        print(activity.add_activity(key, 101, "LOGIN"))
        indexes = activity.collection.index_information()
        print("Unique:", indexes["activity_id_1"]["unique"])
        print("TTL seconds:", indexes["created_at_1"]["expireAfterSeconds"])

        print("\nCONCURRENT FEEDBACK READS")
        for i in range(101, 151):
            repo.collection.update_one(
                {"demo_key": f"benchmark-{i}"},
                {"$setOnInsert": dict(learner_id=i, name=f"Learner {i}",
                                      rating=4,
                                      comment="Practice feedback")},
                upsert=True
            )
        compare_loading(repo)
    except (DatabaseConnectionError, PyMongoError, pyodbc.Error) as e:
        print("Database operation failed:", e)
    finally:
        if repo is not None:
            repo.close()
    print("\nSIMULATED CONNECTION FAILURE")
    retry_demo()


if __name__ == "__main__":
    main()
