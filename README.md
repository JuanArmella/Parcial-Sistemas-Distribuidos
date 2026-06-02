# AWS Serverless Image Processing - Fan-Out & Fan-In

## Descripción

Este proyecto implementa una arquitectura distribuida serverless en AWS para el procesamiento de imágenes utilizando los patrones arquitectónicos Fan-Out y Fan-In.

La solución utiliza servicios administrados de AWS para ejecutar procesos paralelos y consolidar los resultados en un único documento JSON.

## Servicios Utilizados

* Amazon S3
* AWS Lambda
* AWS Step Functions
* Amazon CloudWatch
* AWS IAM

## Arquitectura

### Fan-Out

Cuando una imagen es cargada en Amazon S3, se genera un evento que activa una función Lambda denominada StartWorkflow.

Esta función inicia una máquina de estados en AWS Step Functions que ejecuta en paralelo:

* ThumbnailProcessor
* WebProcessor
* MobileProcessor
* MetadataProcessor

### Fan-In

Una vez finalizan los procesos paralelos, la función Finalizer consolida los resultados y genera un único documento JSON.

## Resultado Final

```json
{
  "imageId": "12345",
  "status": "COMPLETED",
  "thumbnail": "s3://imagenes-salida/thumbnail.jpg",
  "web": "s3://imagenes-salida/web.jpg",
  "mobile": "s3://imagenes-salida/mobile.jpg",
  "metadata": {
    "width": 1920,
    "height": 1080
  }
}
```

## Video de Demostración

Enlace al video:

https://drive.google.com/file/d/1x1WJCY0Ahkx6MUgizlX25J86QH3VAGCf/view?usp=sharing

## Documentación Técnica

Enlace al documento:

https://drive.google.com/file/d/1Ip4rPNUH7FWutctYjXtwEr0zrc46zSbG/view?usp=sharing

## Autor

Juan Manuel Armella
