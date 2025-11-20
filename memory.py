class MemoryBank:
    def __init__(self):
        self.sessions = {}
        self.long_term = []

    def start_session(self, session_id):
        self.sessions[session_id] = {'verifications': []}

    def add_verification(self, session_id, verification):
        if session_id in self.sessions:
            self.sessions[session_id]['verifications'].append(verification)

    def get_session_verifications(self, session_id):
        return self.sessions.get(session_id, {}).get('verifications', [])

    def end_session(self, session_id):
        if session_id in self.sessions:
            self.long_term.extend(self.sessions[session_id]['verifications'])
            del self.sessions[session_id]

    def get_long_term_memory(self):
        return self.long_term
