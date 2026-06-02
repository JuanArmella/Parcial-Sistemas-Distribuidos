import json

def lambda_handler(event, context):
    try:

        print("Extrayendo metadata")
        print(f"Evento recibido: {json.dumps(event)}")

        return {
            "width": 1920,
            "height": 1080
        }

    except Exception as e:

        print(f"ERROR MetadataProcessor: {str(e)}")

        raise e