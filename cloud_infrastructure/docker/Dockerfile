# 1. සැහැල්ලු Python Linux base image එකක් ලබාගැනීම
FROM python:3.11-slim

# 2. Container එක ඇතුළේ වැඩ කරන ප්‍රධාන Folder එක (Working Directory) සකස් කිරීම
WORKDIR /workspace

# 3. පද්ධතියට අවශ්‍ය Linux මෙවලම් කිහිපයක් ස්ථාපනය කිරීම (PostgreSQL database වැඩ සඳහා)
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 4. requirements.txt ෆයිල් එක Container එක ඇතුළට Copy කිරීම
COPY requirements.txt .

# 5. අපේ ඇප් එකට ඕන කරන Python Packages ඔක්කොම Container එක ඇතුළේ Install කිරීම
RUN pip install --no-cache-dir -r requirements.txt

# 6. අපේ ප්‍රධාන 'app' ෆෝල්ඩරය සම්පූර්ණයෙන්ම Container එක ඇතුළට Copy කිරීම
COPY app/ ./app/

# 7. Container එක ඇතුළෙන් පිටතට විවෘත වන Port එක (FastAPI සඳහා සාමාන්‍යයෙන් 8000)
EXPOSE 8000

# 8. Cloud එකේදී සේවාදායකය (Server) පණගන්වන අවසාන Command එක
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]