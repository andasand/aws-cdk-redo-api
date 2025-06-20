from aws_cdk import (
    Stack,
    aws_lambda as _lambda,
    aws_apigateway as apigw,
)
from constructs import Construct

class AwsCdkRedoApiStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        fn = _lambda.Function(
            self, 'RedoHandler',
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler='handler.main',
            code=_lambda.Code.from_asset('lambda')
        )

        api = apigw.RestApi(self, 'RedoApi',
            rest_api_name='Redo Service'
        )

        redos = api.root.add_resource('redos')
        redos.add_method('GET', apigw.LambdaIntegration(fn))
