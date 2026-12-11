
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


class QuestionClassifier:

    def __init__(self):

        self.questions = [
            "What is the minimum attendance?",
            "How much attendance is required?",
            "Can I attend exams with low attendance?",
            "How is student attendance calculated?",

            "When is the semester examination?",
            "What should I bring to the exam hall?",
            "Are mobile phones allowed in exams?",
            "What are the examination rules?",

            "How can I pay my semester fees?",
            "What is the last date for fee payment?",
            "Where can I get my fee receipt?",
            "Is there a late fee charge?",

            "How can I apply for a scholarship?",
            "What documents are needed for scholarships?",
            "Where can I submit my scholarship application?",
            "Who verifies scholarship applications?",

            "What are the hostel timings?",
            "Can visitors enter the hostel?",
            "Who should I contact for hostel problems?",
            "What are the hostel rules?"
        ]

        self.categories = [
            "Attendance", "Attendance", "Attendance", "Attendance",

            "Examination", "Examination", "Examination", "Examination",

            "Fees", "Fees", "Fees", "Fees",

            "Scholarship", "Scholarship", "Scholarship", "Scholarship",

            "Hostel", "Hostel", "Hostel", "Hostel"
        ]

        self.vectorizer = TfidfVectorizer()

        self.model = MultinomialNB()

        self.train_model()

    def train_model(self):

        features = self.vectorizer.fit_transform(
            self.questions
        )

        self.model.fit(features, self.categories)

        print("Question classification model trained successfully!")

    def predict_category(self, question):

        features = self.vectorizer.transform([question])

        prediction = self.model.predict(features)

        return prediction[0]


if __name__ == "__main__":
    classifier = QuestionClassifier()

    questions = [
        "What is the attendance requirement?",
        "When are semester exams conducted?",
        "What is the tuition fee?",
        "Who can apply for scholarship?",
        "What are the hostel facilities?"
    ]

    print("\nQUESTION CLASSIFICATION RESULTS")
    print("--------------------------------")

    for question in questions:
        category = classifier.predict_category(question)
        print("\nQuestion:", question)
        print("Predicted Category:", category)