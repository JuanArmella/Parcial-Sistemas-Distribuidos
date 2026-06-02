import json

def lambda_handler(event, context):
    try:

        print("Consolidando resultados")
        print(f"Resultados recibidos: {json.dumps(event)}")

        resultado = {
            "imageId": "12345",
            "status": "COMPLETED",
            "thumbnail": event[0]["thumbnail"],
            "web": event[1]["web"],
            "mobile": event[2]["mobile"],
            "metadata": {
                "width": event[3]["width"],
                "height": event[3]["height"]
            }
        }

        print(f"Resultado final: {json.dumps(resultado)}")

        return resultado

    except Exception as e:

        print(f"ERROR Finalizer: {str(e)}")

        raise e