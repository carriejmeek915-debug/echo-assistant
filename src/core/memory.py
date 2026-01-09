class Memory:
    def __init__(self):
        self.data_store = {}

    def save(self, key, value):
        self.data_store[key] = value

    def retrieve(self, key):
        return self.data_store.get(key, None)

    def clear(self):
        self.data_store.clear()

    def get_all(self):
        return self.data_store.items()