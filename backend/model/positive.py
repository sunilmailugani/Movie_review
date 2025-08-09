from mongoengine import StringField,Document

class positive_reivew(Document):
    review=StringField()
    meta={
        'collection':'positive_review',
        'db_alias':'default'
    }