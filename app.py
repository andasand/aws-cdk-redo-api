#!/usr/bin/env python3

import aws_cdk as cdk
from aws_cdk_redo_api.aws_cdk_redo_api_stack import AwsCdkRedoApiStack

app = cdk.App()
AwsCdkRedoApiStack(app, "AwsCdkRedoApiStack")
app.synth()
