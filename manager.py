import json
import os
from app.user import User
from app.record import Record

class Manager:
    def __init__(self, user_path='data/users.json', records_dir='data/records'):
        self.user_path = user_path
        self.records_dir = records_dir
        os.makedirs(self.records_dir, exist_ok=True)
        self.users = []
        self.next_user_id = 1
        self.load_users()

    # -------------------- Users --------------------
    def load_users(self):
        try:
            with open(self.user_path, 'r') as f:
                user_data = json.load(f)
        except FileNotFoundError:
            user_data = {}

        self.users = [User(u['user_id'], u['username'], u['password']) for u in user_data.get('users', [])]
        self.next_user_id = user_data.get('next_user_id', 1)

    def save_users(self):
        user_data_to_save = {
            'users': [u.__dict__ for u in self.users],
            'next_user_id': self.next_user_id
        }
        with open(self.user_path, 'w') as f:
            json.dump(user_data_to_save, f, indent=4)

    # -------------------- Records --------------------
    def get_records_path(self, user_id):
        return os.path.join(self.records_dir, f'records_user_{user_id}.json')

    def load_records(self, user_id):
        path = self.get_records_path(user_id)
        try:
            with open(path, 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            data = {"records": []}

        return [Record(r['date'], r['mood'], r['remark'], user_id) for r in data.get('records', [])]

    def save_records(self, user_id, records):
        path = self.get_records_path(user_id)
        data_to_save = {"records": [r.__dict__ for r in records]}
        with open(path, 'w') as f:
            json.dump(data_to_save, f, indent=4)

    # -------------------- Example: Add Record --------------------
    def add_record(self, user_id, date, mood, remark):
        records = self.load_records(user_id)
        records.append(Record(date, mood, remark, user_id))
        self.save_records(user_id, records)
