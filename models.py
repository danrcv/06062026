from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    fio = Column(String(255), nullable=False)
    login = Column(String(100), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    role = Column(String(50), nullable=False)

    orders = relationship("Order", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, login='{self.login}', role='{self.role}')>"


class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    genre = Column(String(100), nullable=False)
    description = Column(Text)
    author = Column(String(255), nullable=False)
    publisher = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False, default="шт")
    stock = Column(Integer, nullable=False, default=0)
    discount = Column(Integer, default=0)
    image = Column(String(255))

    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', price={self.price})>"


class PickupPoint(Base):
    __tablename__ = 'pickup_points'

    id = Column(Integer, primary_key=True, autoincrement=True)
    address = Column(String(255), nullable=False)

    orders = relationship("Order", back_populates="pickup_point")

    def __repr__(self):
        return f"<PickupPoint(id={self.id}, address='{self.address}')>"


class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    book_ids = Column(String(500), nullable=False)
    status = Column(String(50), nullable=False, default="Новый")
    pickup_point_id = Column(Integer, ForeignKey('pickup_points.id'))
    order_date = Column(Date, nullable=False)
    delivery_date = Column(Date, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=True)

    pickup_point = relationship("PickupPoint", back_populates="orders")
    user = relationship("User", back_populates="orders")

    def __repr__(self):
        return f"<Order(id={self.id}, status='{self.status}')>"