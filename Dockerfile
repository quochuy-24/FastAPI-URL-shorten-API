FROM python:3.10-slim AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix="/install" -r requirements.txt

FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends netcat-openbsd && rm -rf /var/lib/apt/lists/*

COPY --from=builder /install /usr/local

COPY waiting.sh ./waiting.sh

COPY ./project/ ./project/

RUN chmod +x ./waiting.sh

CMD ["./waiting.sh","db","5432","uvicorn","project.main:app","--host","0.0.0.0","--port","8000"]






# #using python image
# FROM python:3.10-slim

# #identify work dir
# WORKDIR /app

# COPY requirements.txt .

# RUN pip install --no-cache-dir -r requirements.txt

# # ADD https://raw.githubusercontent.com/vishnubob/wait-for-it/master/wait-for-it.sh /waiting.sh
# # RUN chmod +x /waiting.sh

# COPY ./project/ ./project/


# COPY waiting.sh ./waiting.sh

# RUN chmod +x ./waiting.sh

# CMD ["/waiting.sh", "db:5432", "--","uvicorn","project.main:app","--host","0.0.0.0","--port","8000"]

