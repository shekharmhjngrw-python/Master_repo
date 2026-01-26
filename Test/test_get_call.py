from Helper.APIhelper import check_name_in_resp,check_id
import pytest
from Helper.requestHelper import RequestHelper
from Helper.basehelper import *
from input.costant import StatusCode

@pytest.mark.order(1)
def test_status_code_getusers():
    obj1=RequestHelper('https://stepupandlearn.in/api/getUsers')
    status_code=obj1.get_data(exp_status_code=True)
    assert status_code == StatusCode.ok,'failed due to status code'

@pytest.mark.order(2)
def test_status_code_restobjects():
    obj1=RequestHelper('https://api.restful-api.dev/objects')
    status_code=obj1.get_data(exp_status_code=True)
    assert status_code == StatusCode.ok,'failed due to status code'

@pytest.mark.order(9)
def test_status_code_restids():
    obj1=RequestHelper('https://api.restful-api.dev/objects?id=3&id=5&id=10')
    status_code=obj1.get_data(exp_status_code=True)
    assert status_code == StatusCode.ok,'failed due to status code'

@pytest.mark.order(8)
def test_status_code_restsingleobj():
    obj1=RequestHelper('https://api.restful-api.dev/objects/7')
    status_code=obj1.get_data(exp_status_code=True)
    assert status_code == StatusCode.ok,'failed due to status code'
@pytest.mark.order(7)
def test_status_vusername_vpassword():
    obj1=RequestHelper('https://the-internet.herokuapp.com/basic_auth')
    status_code=obj1.auth_apis('admin','admin',exp_status_code=True)
    assert status_code == StatusCode.ok,'failed due to status code'
@pytest.mark.order(6)
def test_status_vusername_ipassword():
    obj1=RequestHelper('https://the-internet.herokuapp.com/basic_auth')
    status_code=obj1.auth_apis('admin','admin123',exp_status_code=True)
    assert status_code == StatusCode.unauth,'failed due to status code'
@pytest.mark.order(5)
def test_status_iusername_vpassword():
    obj1=RequestHelper('https://the-internet.herokuapp.com/basic_auth')
    status_code=obj1.auth_apis('admin123','admin',exp_status_code=True)
    assert status_code == StatusCode.unauth,'failed due to status code'
@pytest.mark.order(4)
def test_status_iusername_ipassword():
    obj1=RequestHelper('https://the-internet.herokuapp.com/basic_auth')
    status_code=obj1.auth_apis('admin123','admin123',exp_status_code=True)
    assert status_code == StatusCode.unauth,'failed due to status code'

def test_status_code_getusers_status():
    obj1=RequestHelper('https://stepupandlearn.in/api/getUsers')
    result=obj1.get_data(exp_response=True)
    assert result['status'] =='success','failed due to response'

def test_status_code_getusers_message():
    obj1=RequestHelper('https://stepupandlearn.in/api/getUsers')
    result=obj1.get_data(exp_response=True)
    assert 'successfully' in result['message'],'failed due to response'

def test_check_name_Amit():
    obj1=RequestHelper('https://stepupandlearn.in/api/getUsers')
    result=obj1.get_data(exp_response=True)
    assert check_name_in_resp(result,'Amit'),'failed due to name not present'

@pytest.mark.skip
def test_check_name_shekhar():
    obj1=RequestHelper('https://stepupandlearn.in/api/getUsers')
    result=obj1.get_data(exp_response=True)
    assert check_name_in_resp(result,'shekhar'),'failed due to name not present'

def test_check_name_Anjali():
    obj1=RequestHelper('https://stepupandlearn.in/api/getUsers')
    result=obj1.get_data(exp_response=True)
    assert check_name_in_resp(result,'Anjali'),'failed due to name not present'

def test_resp_restids():
    fid=3
    sid=5
    tid=10
    obj1=RequestHelper(f'https://api.restful-api.dev/objects?id={fid}&id={sid}&id={tid}')
    result=obj1.get_data(exp_response=True)
    assert check_id(result,fid),'failed due to id not present'
    assert check_id(result, sid), 'failed due to id not present'
    assert check_id(result, tid), 'failed due to id not present'

def test_resp_restids():
    fid=2
    sid=4
    tid=6
    obj1=RequestHelper(f'https://api.restful-api.dev/objects?id={fid}&id={sid}&id={tid}')
    result=obj1.get_data(exp_response=True)
    assert check_id(result,fid),'failed due to id not present'
    assert check_id(result, sid), 'failed due to id not present'
    assert check_id(result, tid), 'failed due to id not present'