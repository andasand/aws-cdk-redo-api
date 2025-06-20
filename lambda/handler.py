def main(event, context):
    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': '["Redo CDK Init", "Redo Stack", "Redo Deploy"]'
    }
