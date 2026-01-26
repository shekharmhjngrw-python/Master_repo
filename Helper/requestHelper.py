from Helper.basehelper import BASEHELPER
import requests
import json

class RequestHelper(BASEHELPER):
    def __init__(self,api):
        self.api = api
    def __str__(self):
        return f'api is {self.api}'

    def get_data(self,exp_status_code=None,exp_response=None,exp_time=None):
        try:
            resp=requests.get(self.api)
            if exp_status_code:
                return resp.status_code
            elif exp_response:
                return json.loads(resp.content)
            elif exp_time:
                return resp.elapsed.total_seconds()
        except Exception as e:
            print(e)

    def auth_apis(self,username,password,exp_status_code=None,exp_response=None,exp_time=None):
        try:
            resp=requests.get(self.api,auth=(username,password))
            if exp_status_code:
                return resp.status_code
            elif exp_response:
                return json.loads(resp.content)
            elif exp_time:
                return resp.elapsed.total_seconds()
        except Exception as e:
            print(e)


    def post_data(self,exp_status_code=None,exp_response=None,exp_time=None):
        try:
            resp = requests.post(self.api,payload,headers=header)
            if resp.status_code:
                return resp.status_code
            elif exp_response:
                return json.loads(resp.content)
            elif exp_time:
                return resp.elapsed.total_seconds()
        except Exception as e:
            print(e)

    def put_data(self,exp_status_code=None,exp_response=None,exp_time=None):
        try:
            resp = requests.put(self.api,payload,headers=header)
            if resp.status_code:
                return resp.status_code
            elif exp_response:
                return json.loads(resp.content)
            elif exp_time:
                return resp.elapsed.total_seconds()
        except Exception as e:
            print(e)

    def patch_data(self,exp_status_code=None,exp_response=None,exp_time=None):
        try:
            resp = requests.patch(self.api,payload,headers=header)
            if resp.status_code:
                return resp.status_code
            elif exp_response:
                return json.loads(resp.content)
            elif exp_time:
                return resp.elapsed.total_seconds()
        except Exception as e:
            print(e)

    def delete_data(self,exp_status_code=None,exp_response=None,exp_time=None):
        try:
            resp = requests.delete(self.api)
            if resp.status_code:
                return resp.status_code
            elif exp_response:
                return json.loads(resp.content)
            elif exp_time:
                return resp.elapsed.total_seconds()
        except Exception as e:
            print(e)

