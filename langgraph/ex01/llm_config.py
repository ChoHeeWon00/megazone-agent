import os
from langchain_aws import ChatBedrockConverse
from langchain_aws import BedrockEmbeddings

def get_llm(model:str = "BEDROCK_MODEL_ID", max_token:int=512, temperature: float=0.3):
    return ChatBedrockConverse(
        model=os.getenv(model),
        region_name=os.getenv("AWS_DEFAULT_REGION"),
        max_tokens=max_token,
        temperature=temperature,
        credentials_profile_name="my-bedrock"
    )
def get_emb():
    return BedrockEmbeddings(
        model_id=os.getenv("BEDROCK_EMBEDDING_ID"),
        credentials_profile_name="my-bedrock"
    )