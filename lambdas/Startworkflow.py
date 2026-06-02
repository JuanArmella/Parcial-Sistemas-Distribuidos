import json
import boto3

stepfunctions = boto3.client('stepfunctions')

STATE_MACHINE_ARN = 'arn:aws:states:us-east-1:910321622832:stateMachine:ImageProcessingWorkflow'

def lambda_handler(event, context):

    response = stepfunctions.start_execution(
        stateMachineArn=STATE_MACHINE_ARN,
        input=json.dumps(event)
    )

    return {
        'statusCode': 200,
        'body': json.dumps(response)
    }