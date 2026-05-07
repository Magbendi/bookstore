from  rest_framework import serializers
from books.models import Book,Author

class BookSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Book
        fields = ["id", "title", "genre", "price", "stock", "language", "author"]

class AuthorSerializer(serializers.ModelSerializer):
    books = BookSerializer(many = True, read_only= True)
    class Meta:
        model = Author
        fields =["name", "gender", "born", "books"]