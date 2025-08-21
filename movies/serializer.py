from django.db.models import Avg
from rest_framework import serializers
from actors.serializers import ActorSerializers
from movies.models import Movie
from movies.models import Genre
from genres.serializers import GenreSerializer
from movies.models import Actor


class MovieSerializer(serializers.ModelSerializer):
    
    class Meta:
        model=Movie
        fields='__all__'
#No serialazer e permitido fazer validações nos campos
    def validate_release_date(self, value):
        if value.year < 1990:
            raise serializers.ValidationError('A data de lançamento não pode ser anterior a 1990')
        return value
        
    def validate_resume(self, value):
        if len(value) > 100:
            raise serializers.ValidationError('Este campo não pode conter mais de 100 caracteres')
        return value
    
class MovieListDetailSerializer(serializers.ModelSerializer):
    actors = ActorSerializers(many=True)
    genre = GenreSerializer
    rate = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'genre', 'actors', 'release_date', 'rate', 'resume']

    def get_rate(self, obj):
       rate = obj.reviews.aggregate(Avg('stars'))['stars__avg']

       if rate:
           return round(rate, 2)
       return None    