FROM python:3.12-slim

# Ishchi katalog
WORKDIR /app

# Kerakli paketlarni o‘rnatish
RUN apt-get update && apt-get install -y build-essential python3-dev gcc

# Kutubxonalarni o‘rnatish
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt nuitka

# Bot faylini nusxalash
COPY bot.py .

# Python kodni .bin faylga kompilyatsiya qilish
RUN nuitka --onefile --standalone bot.py

# Faqat binary faylni qoldirish
RUN rm bot.py

# Port
EXPOSE 8080

# Binary faylni ishga tushirish
CMD ["./bot.bin"]
