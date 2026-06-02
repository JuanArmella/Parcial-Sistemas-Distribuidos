import json

def lambda_handler(event, context):
    try:

        print("Procesando thumbnail")
        print(f"Evento recibido: {json.dumps(event)}")

        return {
            "thumbnail": "s3://imagenes-salida/thumbnail.jpg"
        }

    except Exception as e:

        print(f"ERROR ThumbnailProcessor: {str(e)}")

        raise e