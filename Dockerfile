FROM python:3.11-slim

WORKDIR /app

COPY pam_final/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY pam_final/ ./pam_final/

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

ENTRYPOINT ["streamlit", "run", "pam_final/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
