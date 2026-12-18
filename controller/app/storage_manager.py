import os 
import httpx

CLOUD1_URL = os.getenv("CLOUD1_URL","http://127.0.0.1:8001")
CLOUD2_URL = os.getenv("CLOUD2_URL","http://127.0.0.1:8002")

current_node_index=0

STORAGE_NODES = {
    "Cloud1":{
        "url" : CLOUD1_URL
    },
    "Cloud2":{
        "url" : CLOUD2_URL
    }
}

def check_node_health(node_url):
    try:
        response = httpx.get(node_url+"/internal/health",timeout=3)
        if response.is_success:
            return True
        else:
            return False

    except httpx.RequestError:
        return False
    

def get_healthy_nodes():
    nodes=[]
    for NODE_NAME,NODE_CONFIG in STORAGE_NODES.items():
        URL = NODE_CONFIG['url']
        if check_node_health(URL) == True:
            NODE_INFO = {
                "name" : NODE_NAME,
                "url" : URL
            }
            nodes.append(NODE_INFO)
    return nodes


def select_storage_node():
    node=get_healthy_nodes()
    for current_node_index in node:
        