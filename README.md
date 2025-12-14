# Database Deep Dive 🗄️

A Django project for learning and experimenting with database concepts, ORM features, and query optimization.

> ⚠️ **Work in Progress** - This project is being built as a learning journey to deeply understand Django's database layer.

## 📚 Learning Goals

- [ ] Django ORM fundamentals
- [ ] Model relationships (ForeignKey, ManyToMany, OneToOne)
- [ ] Query optimization (select_related, prefetch_related)
- [ ] Aggregations and annotations
- [ ] Database indexing
- [ ] Raw SQL queries
- [ ] Transactions
- [ ] Database migrations

## 🏗️ Current Models

```
Restaurant
├── name (CharField)
├── website (URLField)
├── date_opened (DateField)
├── latitude (FloatField)
├── longitude (FloatField)
└── restaurant_type (CharField with choices: Indian, Persian, Chinese, Other)

Rating
├── user (ForeignKey → User)
├── restaurant (ForeignKey → Restaurant)
└── rating (PositiveIntegerField)

Sale
├── restaurant (ForeignKey → Restaurant, nullable)
├── income (DecimalField)
└── datetime (DateTimeField)
```

## 🚀 Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/database-deep-dive.git
cd database-deep-dive

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

## 🛠️ Tech Stack

- Python 3.x
- Django 6.0
- SQLite (development)

## 📝 Notes

This is a personal learning project. The codebase will evolve as I explore different database concepts and Django ORM features.

## 📄 License

MIT

