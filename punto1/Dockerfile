# Imagen oficial de AWS Lambda para Python 3.11
FROM public.ecr.aws/lambda/python:3.11

WORKDIR ${LAMBDA_TASK_ROOT}

# Instala dependencias primero (mejor cacheo)
COPY requirements.txt ${LAMBDA_TASK_ROOT}
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código correcto (app.py)
COPY app.py ${LAMBDA_TASK_ROOT}

# EntryPoint de Lambda: modulo.handler  ->  app.py + variable mangum
CMD ["app.mangum"]
