FROM python:3.12

WORKDIR /app

RUN pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock* ./

COPY . .

RUN pdm install --prod --no-editable

ENTRYPOINT [ "pdm", "run" , "python", "-m", "user_backend"]