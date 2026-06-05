from database import get_session, User, Book, PickupPoint, Order
from datetime import date, timedelta


def seed_database():
    """Заполнение базы данных начальными данными"""
    session = get_session()

    try:
        # Проверяем, есть ли уже данные
        if session.query(User).count() > 0:
            print("База данных уже содержит данные. Пропуск инициализации.")
            return

        print("Начинаем заполнение базы данных...")

        # Создание пользователей
        users = [
            User(fio="Иванов Иван Иванович", login="ivan@mail.ru", password="12345", role="Администратор"),
            User(fio="Петров Петр Петрович", login="petr@mail.ru", password="12345", role="Менеджер"),
            User(fio="Сидорова Анна Сергеевна", login="anna@mail.ru", password="12345", role="Авторизированный клиент"),
            User(fio="Кузнецов Дмитрий Алексеевич", login="dmitry@mail.ru", password="12345", role="Авторизированный клиент"),
            User(fio="Смирнова Елена Владимировна", login="elena@mail.ru", password="12345", role="Менеджер"),
        ]
        session.add_all(users)
        session.flush()
        print(f"Добавлено {len(users)} пользователей")

        # Создание книг
        books = [
            Book(
                title="Война и мир",
                genre="Роман-эпопея",
                description="Великое произведение Льва Толстого о судьбах людей в эпоху наполеоновских войн.",
                author="Лев Толстой",
                publisher="Эксмо",
                price=850.00,
                unit="шт",
                stock=15,
                discount=10,
                image="voyna_i_mir.jpg"
            ),
            Book(
                title="Преступление и наказание",
                genre="Роман",
                description="Социально-психологический роман Федора Достоевского о студенте Раскольникове.",
                author="Федор Достоевский",
                publisher="АСТ",
                price=620.00,
                unit="шт",
                stock=8,
                discount=25,
                image="prestuplenie_i_nakazanie.jpg"
            ),
            Book(
                title="Мастер и Маргарита",
                genre="Роман-мистерия",
                description="Гениальное произведение Михаила Булгакова о дьяволе, посетившем Москву 1930-х годов.",
                author="Михаил Булгаков",
                publisher="Азбука",
                price=720.00,
                unit="шт",
                stock=20,
                discount=15,
                image="master_i_margarita.jpg"
            ),
            Book(
                title="1984",
                genre="Антиутопия",
                description="Роман Джорджа Оруэлла о тоталитарном режиме и потере свободы.",
                author="Джордж Оруэлл",
                publisher="АСТ",
                price=540.00,
                unit="шт",
                stock=5,
                discount=0,
                image="1984.jpg"
            ),
            Book(
                title="Гарри Поттер и философский камень",
                genre="Фэнтези",
                description="Первая книга о юном волшебнике Гарри Поттере от Джоан Роулинг.",
                author="Джоан Роулинг",
                publisher="РОСМЭН",
                price=890.00,
                unit="шт",
                stock=0,
                discount=30,
                image="garri_potter.jpg"
            ),
            Book(
                title="Анна Каренина",
                genre="Роман",
                description="История трагической любви замужней женщины Анны Карениной.",
                author="Лев Толстой",
                publisher="Эксмо",
                price=780.00,
                unit="шт",
                stock=12,
                discount=5,
                image="anna_karenina.jpg"
            ),
            Book(
                title="Двенадцать стульев",
                genre="Сатирический роман",
                description="Похождение Остапа Бендера в поисках сокровищ мадам Петуховой.",
                author="Илья Ильф и Евгений Петров",
                publisher="АСТ",
                price=590.00,
                unit="шт",
                stock=7,
                discount=20,
                image="12_stulyev.jpg"
            ),
            Book(
                title="Тихий Дон",
                genre="Роман-эпопея",
                description="Судьба донского казачества в годы Первой мировой и Гражданской войны.",
                author="Михаил Шолохов",
                publisher="Азбука",
                price=950.00,
                unit="шт",
                stock=3,
                discount=0,
                image="tihiy_don.jpg"
            ),
            Book(
                title="Идиот",
                genre="Роман",
                description="История князя Мышкина, столкнувшегося с жестокостью и лицемерием общества.",
                author="Федор Достоевский",
                publisher="Эксмо",
                price=680.00,
                unit="шт",
                stock=9,
                discount=12,
                image="idiot.jpg"
            ),
            Book(
                title="Мертвые души",
                genre="Поэма",
                description="Путешествие Чичикова по России с целью скупки мертвых душ крестьян.",
                author="Николай Гоголь",
                publisher="АСТ",
                price=450.00,
                unit="шт",
                stock=25,
                discount=18,
                image="mertvye_dushi.jpg"
            ),
            Book(
                title="Евгений Онегин",
                genre="Роман в стихах",
                description="Знаменитый роман в стихах Александра Пушкина о судьбе дворянской молодежи.",
                author="Александр Пушкин",
                publisher="Азбука",
                price=520.00,
                unit="шт",
                stock=18,
                discount=8,
                image="evgeniy_onegin.jpg"
            ),
            Book(
                title="Отцы и дети",
                genre="Роман",
                description="Конфликт поколений в произведении Ивана Тургенева.",
                author="Иван Тургенев",
                publisher="Эксмо",
                price=480.00,
                unit="шт",
                stock=11,
                discount=0,
                image="otcy_i_deti.jpg"
            ),
        ]
        session.add_all(books)
        session.flush()
        print(f"Добавлено {len(books)} книг")

        # Создание пунктов выдачи
        pickup_points = [
            PickupPoint(address="г. Москва, ул. Тверская, д. 15, ТЦ 'Галерея', 2 этаж"),
            PickupPoint(address="г. Санкт-Петербург, Невский пр., д. 45, БЦ 'Невский', 1 этаж"),
            PickupPoint(address="г. Новосибирск, пр. Ленина, д. 30, ТРЦ 'Сити Молл', 3 этаж"),
            PickupPoint(address="г. Екатеринбург, ул. Ленина, д. 25, ТЦ 'Пассаж', 1 этаж"),
            PickupPoint(address="г. Казань, ул. Баумана, д. 58, ТЦ 'Родина', 2 этаж"),
        ]
        session.add_all(pickup_points)
        session.flush()
        print(f"Добавлено {len(pickup_points)} пунктов выдачи")

        # Создание заказов
        today = date.today()
        
        orders = [
            Order(
                book_ids="1,3,5",
                status="Завершен",
                pickup_point_id=pickup_points[0].id,
                order_date=today - timedelta(days=15),
                delivery_date=today - timedelta(days=10),
                user_id=users[2].id  # Анна Сидорова
            ),
            Order(
                book_ids="2,4",
                status="В пути",
                pickup_point_id=pickup_points[1].id,
                order_date=today - timedelta(days=5),
                delivery_date=today + timedelta(days=2),
                user_id=users[2].id  # Анна Сидорова
            ),
            Order(
                book_ids="6,7,8",
                status="Новый",
                pickup_point_id=pickup_points[2].id,
                order_date=today - timedelta(days=2),
                delivery_date=today + timedelta(days=5),
                user_id=users[3].id  # Дмитрий Кузнецов
            ),
            Order(
                book_ids="9,10",
                status="Ожидает получения",
                pickup_point_id=pickup_points[0].id,
                order_date=today - timedelta(days=8),
                delivery_date=today - timedelta(days=1),
                user_id=users[3].id  # Дмитрий Кузнецов
            ),
            Order(
                book_ids="1,2,3,4,5",
                status="В пути",
                pickup_point_id=pickup_points[3].id,
                order_date=today - timedelta(days=3),
                delivery_date=today + timedelta(days=4),
                user_id=users[2].id  # Анна Сидорова
            ),
            Order(
                book_ids="11,12",
                status="Новый",
                pickup_point_id=pickup_points[4].id,
                order_date=today - timedelta(days=1),
                delivery_date=today + timedelta(days=7),
                user_id=users[3].id  # Дмитрий Кузнецов
            ),
            Order(
                book_ids="7,9,11",
                status="Завершен",
                pickup_point_id=pickup_points[1].id,
                order_date=today - timedelta(days=20),
                delivery_date=today - timedelta(days=15),
                user_id=users[2].id  # Анна Сидорова
            ),
            Order(
                book_ids="3,6,10",
                status="Ожидает получения",
                pickup_point_id=pickup_points[2].id,
                order_date=today - timedelta(days=10),
                delivery_date=today - timedelta(days=3),
                user_id=users[3].id  # Дмитрий Кузнецов
            ),
            Order(
                book_ids="4,8,12",
                status="В пути",
                pickup_point_id=pickup_points[4].id,
                order_date=today - timedelta(days=4),
                delivery_date=today + timedelta(days=1),
                user_id=users[2].id  # Анна Сидорова
            ),
            Order(
                book_ids="1,5,11",
                status="Новый",
                pickup_point_id=pickup_points[3].id,
                order_date=today - timedelta(days=0),
                delivery_date=today + timedelta(days=6),
                user_id=users[3].id  # Дмитрий Кузнецов
            ),
        ]
        session.add_all(orders)
        print(f"Добавлено {len(orders)} заказов")

        session.commit()
        print("\n" + "="*50)
        print("База данных успешно инициализирована начальными данными!")
        print(f"  - Пользователей: {len(users)}")
        print(f"  - Книг: {len(books)}")
        print(f"  - Пунктов выдачи: {len(pickup_points)}")
        print(f"  - Заказов: {len(orders)}")
        print("="*50)

    except Exception as e:
        session.rollback()
        print(f"Ошибка при инициализации базы данных: {e}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    seed_database()