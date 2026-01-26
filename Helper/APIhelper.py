


def check_name_in_resp(resp,name):
    try:
        list_name = []
        for i in resp['data']:
            list_name.append(i['firstname'])
        list_name = set(list_name)
        if name in list_name:
            return True
        else:
            return False
    except Exception as e:
        print(e)

def check_id(resp,id):
    try:
        id_list=[]
        for i in resp:
            id_list.append(i['id'])
        if str(id) in id_list:
            return True
        else:
            return False
    except Exception as e:
        print(e)
