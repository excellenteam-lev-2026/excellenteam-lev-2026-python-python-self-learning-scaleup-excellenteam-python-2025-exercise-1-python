class PostOffice:
    def __init__(self, users):
        # נשמור לכל משתמש inbox משלו
        self.boxes = {}
        for user in users:
            self.boxes[user] = []

        self.next_id = 1  # מזהה הודעה

    def send_message(self, sender, receiver, title, body, urgent=False):
        # בדיקה אם המשתמש קיים
        if receiver not in self.boxes:
            raise KeyError("user does not exist")

        msg = {
            "id": self.next_id,
            "from": sender,
            "title": title,
            "body": body,
            "unread": True,
            "urgent": urgent
        }

        self.boxes[receiver].append(msg)
        self.next_id += 1

        return msg["id"]

    def read_inbox(self, user, n=None):
        if user not in self.boxes:
            raise KeyError("user does not exist")

        inbox = self.boxes[user]

        # אם לא נתנו n  מחזירים הכל
        if n is None:
            selected = inbox[:]
        else:
            selected = inbox[:n]

        #  הודעות דחופות קודם
        selected = sorted(selected, key=lambda m: not m["urgent"])

        # מסמנים כהודעות שנקראו
        for msg in selected:
            msg["unread"] = False

        return selected

    def search_inbox(self, user, text):
        if user not in self.boxes:
            raise KeyError("user does not exist")

        results = []

        # חיפוש גם בכותרת וגם בתוכן
        for msg in self.boxes[user]:
            if text in msg["title"] or text in msg["body"]:
                results.append(msg)

        return results


if __name__ == "__main__":
    pass