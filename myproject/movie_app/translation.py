from .models import Country, Director, Actor,Genre,Movie,MovieLanguages
from modeltranslation.translator import TranslationOptions,register


@register(Country)
class ProductTranslationOptions(TranslationOptions):
    field=('country_name',)



@register(Director)
class DirectorTranslationOptions(TranslationOptions):
    field=('director_name','bio')


@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    field=('actor_name','bio',)


@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    field=('genre_name',)

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    field=('movie_name''description',)


@register(MovieLanguages)
class MovieLanguagesTranslationOptions(TranslationOptions):
    field=('Language',)