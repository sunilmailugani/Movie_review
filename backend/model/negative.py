from mongoengine import StringField, Document
class negative_review(Document):
    review=StringField()
    meta={
        'collection':'negative_review',
        'db_alias':'default'
    }

