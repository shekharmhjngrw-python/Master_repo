from abc import ABC, abstractmethod

class BASEHELPER():
    @abstractmethod
    def get_data(self):
        pass
    @abstractmethod
    def post_data(self):
        pass
    @abstractmethod
    def put_data(self):
        pass
    @abstractmethod
    def patch_data(self):
        pass
    @abstractmethod
    def delete_data(self):
        pass