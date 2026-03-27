class PostOffice:
    """
    A Post Office class. Allows users to message each other.
    """

    def __init__(self, usernames):
        self.message_id = 0
        self.boxes = {user: [] for user in usernames}
        
    def send_message(self, sender, recipient, message_body, urgent=False):
        """
        Send a message to a recipient. Urgent messages appear first.
        """
        user_box = self.boxes[recipient]
        self.message_id = self.message_id + 1
        message_details = {
            'id': self.message_id,
            'body': message_body,
            'sender': sender,
        }
        if urgent:
            user_box.insert(0, message_details)
        else:
            user_box.append(message_details)
        return self.message_id

# --- הפונקציות החדשות שהוספנו---

    def read_inbox(self, user_name, n=None):
        """
        Returns the first n messages from the user's box and removes them.
        If n is None, returns all messages.
        """
        if user_name not in self.boxes or not self.boxes[user_name]:
            return []

        # קביעת כמות ההודעות לקריאה (n או הכל)
        count = n if n is not None else len(self.boxes[user_name])
        
        # הוצאת ההודעות מהתיבה (חיתוך הרשימה)
        messages_to_read = self.boxes[user_name][:count]
        self.boxes[user_name] = self.boxes[user_name][count:]
        
        return messages_to_read

    def search_inbox(self, user_name, query):
        """
        Returns a list of all messages containing the query string in their body.
        """
        if user_name not in self.boxes:
            return []

        results = []
        for msg in self.boxes[user_name]:
            # חיפוש המחרוזת בגוף ההודעה 
            if query.lower() in msg['body'].lower():
                results.append(msg)
        
        return results


if __name__ == '__main__':
    # בדיקה:
    po = PostOffice(['Yael', 'Instructor'])
    
    # שליחת הודעות
    po.send_message('Yael', 'Instructor', 'Hello! This is urgent', urgent=True)
    po.send_message('Yael', 'Instructor', 'This is a normal message')
    
    # חיפוש
    print(f"Search 'urgent': {po.search_inbox('Instructor', 'urgent')}")
    
    # קריאה
    print(f"Read 1 message: {po.read_inbox('Instructor', 1)}")
    print(f"Remaining in inbox: {po.read_inbox('Instructor')}")


# Output:
# Search 'urgent': [{'id': 1, 'body': 'Hello! This is urgent', 'sender': 'Yael'}]
# Read 1 message: [{'id': 1, 'body': 'Hello! This is urgent', 'sender': 'Yael'}]
# Remaining in inbox: [{'id': 2, 'body': 'This is a normal message', 'sender': 'Yael'}]