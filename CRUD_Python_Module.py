# Example Python Code to Insert a Document

from pymongo import MongoClient
from pymongo.errors import PyMongoError



class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Initializing the MongoClient. This is hard-wired to use the aac
        # database, the animals collection, and the aac user.
        #
        # Connection Variables
        #
        USER = username
        PASS = password
        HOST = "127.0.0.1"
        PORT = 27017
        DB = "aac"
        COL = "animals"
        #
        # Initialize Connection
        #
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER, PASS, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Method to add new documents to the collection
    def create(self, data):
        
        # Input valudation
        if data and isinstance(data,dict):
            try:
                result = self.collection.insert_one(data)
                return result.acknowledged
            
            # Exception Handling
            except PyMongoError as e:
                print("Error inserting document.", e)
                return False
       
        # If no data exists
        else:
            print("Nothing to save, because data parameter is empty")
            return False

    # method to search for documents in the collection
    def read(self, query):
        
        # Data validation for blank search removed, so dashboard could download all
        try:  
            found = self.collection.find(query)
            return list(found)
            
            # Exception handling
        except PyMongoError as e:
            print("Error finding document:", e)
            return []

        
    def update(self, query, keyVal, many=False):
        
        #Input validation
        if not query or not isinstance(query, dict):
            raise ValueError("Query must be a non-empty dictionary.")
        if not keyVal or not isinstance(keyVal, dict):
            raise ValueError("New values must be a non-empty dictionary.")
        try:
            update_doc = {"$set": keyVal}
            if many:
                result = self.collection.update_many(query, update_doc)
            else:
                result = self.collection.update_one(query, update_doc)
            return result.modified_count
        
        # Error handling
        except PyMongoError as e:
            print("Error updating document:", e)
            return 0

    def delete(self, query, many = False):
        
        # Input validation
        if not query:
            raise ValueError("Query must be provided")
        try:
            if many:
                result = self.collection.delete_many(query)
            else:
                result = self.collection.delete_one(query)
            return result.deleted_count
        
        # Exception handling
        except PyMongoError as e:
            print("Error deleting document:", e)
            return 0



