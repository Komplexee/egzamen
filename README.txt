Проект: TaskFlowAPI
Задача: Реализовать API эндпоинты для модели Task.
Исходные условия:
    • Проект Django (TaskFlowAPI) и приложение (tasks) уже созданы.
    • django-rest-framework добавлен в INSTALLED_APPS.
    • База данных использует настройки по умолчанию (sqlite3).
    • Вам необходимо работать в следующих файлах приложения tasks:
        ◦ models.py
        ◦ serializers.py
        ◦ views.py
        ◦ urls.py
Шаги к выполнению:
1. Модель (models.py):
    • Откройте файл tasks/models.py.
    • Определите модель Task со следующими полями:
        ◦ title (CharField, макс. длина 200) — заголовок задачи. Обязательное поле.
        ◦ description (TextField, пустое по умолчанию) — подробное описание.
        ◦ status (CharField с choices). Варианты:
            ▪ 'pending' — 'В ожидании'
            ▪ 'in_progress' — 'В работе'
            ▪ 'completed' — 'Завершено'
        ◦ priority (CharField с choices). Варианты:
            ▪ 'low' — 'Низкий'
            ▪ 'medium' — 'Средний'
            ▪ 'high' — 'Высокий'
        ◦ due_date (DateField, может быть пустым) — срок выполнения.
        ◦ created_at (DateTimeField, auto_now_add=True) — автоматически при создании.
    • Значения по умолчанию: status='pending', priority='medium'.
    • Добавьте метод __str__, который возвращает title.
2. Сериализатор (serializers.py):
    • Создайте файл serializers.py в приложении tasks, если его нет.
    • Импортируйте модель Task и serializers из rest_framework.
    • Создайте класс TaskSerializer, унаследованный от ModelSerializer.
    • В классе Meta укажите модель Task и все поля ('__all__').
3. Представление (views.py):
    • Откройте файл tasks/views.py.
    • Импортируйте модель Task и сериализатор TaskSerializer.
    • Импортируйте viewsets из rest_framework.
    • Создайте класс TaskViewSet, унаследованный от ModelViewSet.
    • В классе укажите:
python
queryset = Task.objects.all().order_by('-created_at')  # Сортировка по новым
serializer_class = TaskSerializer
4. Маршрутизация (urls.py):
    • Откройте файл tasks/urls.py.
    • Импортируйте TaskViewSet и DefaultRouter из rest_framework.routers.
    • Создайте экземпляр роутера: router = DefaultRouter().
    • Зарегистрируйте TaskViewSet с префиксом 'tasks'.
    • Добавьте router.urls в список urlpatterns.
5. Финализация:
    • Создайте и примените миграции:
bash
python manage.py makemigrations
python manage.py migrate
    • Запустите сервер разработчика (python manage.py runserver) и проверьте API по адресу: http://127.0.0.1:8000/api/tasks/.
Что должно работать в итоге:
    • GET api/tasks/ — список всех задач (отсортированный по дате создания).
    • POST api/tasks/ — создание новой задачи (отправка JSON).
    • GET api/tasks/<id>/ — получение одной задачи.
    • PUT/PATCH api/tasks/<id>/ — полное/частичное обновление задачи.
    • DELETE api/tasks/<id>/ — удаление задачи.
Пример JSON для POST-запроса:
json
{
  "title": "Сдать экзамен по Django",
  "description": "Реализовать CRUD API для задач",
  "status": "in_progress",
  "priority": "high",
  "due_date": "2023-12-20"
}


Модель реализована со ВСЕМИ полями, включая правильные choices для status и priority, и значениями по умолчанию.

Сериализатор и ViewSet реализованы корректно, в queryset есть сортировка order_by('-created_at').

Роутинг через DefaultRouter настроен правильно.

Все миграции применены.

Все 5 CRUD-операций работают без ошибок. В ответах корректно отображаются значения choices (например, "status": "in_progress").

Чистый код, без лишних импортов.





Что должно работать в итоге:
    • GET api/tasks/ — список всех задач (отсортированный по дате создания).
    • POST api/tasks/ — создание новой задачи (отправка JSON).
    • GET api/tasks/<id>/ — получение одной задачи.
    • PUT/PATCH api/tasks/<id>/ — полное/частичное обновление задачи.
    • DELETE api/tasks/<id>/ — удаление задачи.
Пример JSON для POST-запроса:
json
{
  "title": "Сдать экзамен по Django",
  "description": "Реализовать CRUD API для задач",
  "status": "in_progress",
  "priority": "high",
  "due_date": "2023-12-20"
}
