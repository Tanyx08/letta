__version__ = "0.3.7"

from memgpt.client.client import create_client
from memgpt.client.admin import Admin
from memgpt.client.client import create_client, LocalClient, RESTClient

class MemGPT:
    def __init__(self, base_url=None, token=None, **kwargs):
        # 如果提供 base_url，就创建 REST 客户端；否则使用本地客户端
        if base_url:
            self.client = RESTClient(base_url, token, **kwargs)
        else:
            self.client = LocalClient(**kwargs)

    def __getattr__(self, name):
        """代理所有调用到内部 client"""
        return getattr(self.client, name)
