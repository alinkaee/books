from django.db import models
from django.urls import reverse

class Genre(models.Model):
    name = models.CharField(max_length=200,
                            help_text='Введите жанр',
                            verbose_name='Жанр книги')
    def __str__(self):
        return self.name

class Language(models.Model):
    name = models.CharField(max_length=20,
                            help_text='Введите язык book',
                            verbose_name='Language книги')
    def __str__(self):
        return self.name

class Publisher(models.Model):
    name = models.CharField(max_length=20,
                            help_text='Введите издательство книги',
                            verbose_name='Издательство')
    def __str__(self):
        return self.name

class Author(models.Model):
    first_name = models.CharField(max_length=100,
                            help_text='Введите имя автора',
                            verbose_name='Имя автора')
    last_name = models.CharField(max_length=100,
                                  help_text='Введите фамилию автора',
                                  verbose_name='Фамилия автора')
    date_of_brith = models.DateField(help_text='Введите дату рождения авторааа',
                                     verbose_name='Дата рождения',
                                     null=True, blank=True)
    about = models.TextField(help_text='Введите сведения об авторе',
                             verbose_name='Сведения об авторе')
    photo = models.ImageField(upload_to='images',
                              help_text='вставьте фото вавтора',
                              verbose_name='Фото автора',
                              null=True, blank=True)
    def __str__(self):
        return self.last_name

class Book(models.Model):
    title = models.CharField(max_length=200,
                             help_text='Введите назвние книги',
                             verbose_name='Название книги')
    genre = models.ForeignKey('Genre', on_delete=models.CASCADE,
                             help_text='выберите жанр книги',
                             verbose_name='Жанр книги')
    language = models.ForeignKey('Language', on_delete=models.CASCADE,
                              help_text='выберите язык книги',
                              verbose_name='Язык книги')
    year = models.CharField(max_length=4,
                            help_text='укажите год издания книги',
                            verbose_name='годик издания')
    author = models.ManyToManyField('Author', help_text='выберите автора',
                                    verbose_name='автор книги')
    summary = models.TextField(max_length=1000,
                               help_text='введите краткое описание книги',
                               verbose_name='аннотация')
    isbn = models.CharField(max_length=13,
                            help_text='должно содержать 13 символов',
                            verbose_name='ISBN книги')
    price = models.DecimalField(decimal_places=2, max_digits=7,
                                help_text='введите цену книги',
                                verbose_name='цена (руб.)')
    photo = models.ImageField(upload_to='images', help_text='вставьте картинку для обложки книжки',
                              verbose_name='обложка')

    def display_author(self):
        return ', ' .join([author.last_name for author in self.author.all()])
    display_author.short_description = 'авторы'
    def __str__(self):
        return self.title


    def get_absolute_url(self):
        return reverse('book-detail', args=[str(self.id)])


class Status(models.Model):
        name = models.CharField(max_length=20,
                                help_text='введите статус экземпляра книги',
                                verbose_name='статус книги')

        def __str__(self):
            return self.name

class BookInstance(models.Model):
        book = models.ForeignKey('Book', on_delete=models.CASCADE, null=True)
        inv_nom = models.CharField(max_length=20,
                                   null=True,
                                   help_text='Введите инвертарный номер',
                                   verbose_name='Инвертарный номер')
        status = models.ForeignKey ('Status', on_delete=models.CASCADE, null=True,
                                    help_text='Измменить состояние экземпляра',
                                    verbose_name='Статус экземпляра')

        def __str__(self):
            return '%s %s %s' % (self.inv_nom, self.book, self.status)


