import json

def lambda_handler(event, context):
    try:

        print("Procesando versión web")
        print(f"Evento recibido: {json.dumps(event)}")

        return {
            "web": "s3://imagenes-salida/web.jpg"
        }

    except Exception as e:

        print(f"ERROR WebProcessor: {str(e)}")

        raise e