class Message:
    def __init__(self, sender, title, body):
        self.sender = sender
        self.title = title
        self.body = body
        self.is_read = False 

class PostOffice:
    def __init__(self):
        self.boxes = {}

    def send_message(self, sender, recipient, title, body):
        if recipient not in self.boxes:
            self.boxes[recipient] = []
        
        new_message = Message(sender, title, body)
        self.boxes[recipient].append(new_message)

    def read_inbox(self, username, n=None):
        if username not in self.boxes:
            return []
            
        unread = [msg for msg in self.boxes[username] if not msg.is_read]
        
        if n is not None:
            unread = unread[:n]
            
        for msg in unread:
            msg.is_read = True
            
        return unread

    def search_inbox(self, username, substring):
        if username not in self.boxes:
            return []
            
        results = []
        for msg in self.boxes[username]:
            if substring in msg.title or substring in msg.body:
                results.append(msg)
                
        return results
