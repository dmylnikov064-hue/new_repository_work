import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType
from vk_api.utils import get_random_id

def write_message(user, message):
    authorize.method('messages.send', {'user_id': user, 'message': message, 'random_id': get_random_id()})

token = 'vk1.a.7mta_kPyLRzcOgFQ5QJtKZx6-CqIs8wvyiGZIeMHpr6UVgDbt40KdM72-A9AlCoHZQUeqjEvf75RxisrRwQG6lHGwiuXc81H0efmlceLTZI7JK19_U72GabY44kDnCuArNhE0l5q29Q4Fo6HjhsZdqPksw31z7ptclPpA8a6W5pPTn5E6_AsEzyRKSmLMMPpwjJmBSrm4gKFTUSQ6wAtrw'
authorize = vk_api.VkApi(token=token)
longpoll = VkLongPoll(authorize)
#  longpoll = vk_api.longpoll.VkLongPoll(authorize)

for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
        received_message = event.text.lower()
        user = event.user_id
        if received_message == 'привет':
            write_message(user, 'Привет!')
        elif received_message == 'пока':
            write_message(user, 'До новых встреч, пиши, как появится свободная минутка!')
