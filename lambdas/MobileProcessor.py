import json

def lambda_handler(event, context):
    try:

        print("Procesando versión móvil")
        print(f"Evento recibido: {json.dumps(event)}")

        return {
            "mobile": "s3://imagenes-salida/mobile.jpg"
        }

    except Exception as e:

        print(f"ERROR MobileProcessor: {str(e)}")

        raise e