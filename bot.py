
import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType

# ВСТАВЛЕННЫЙ ТОКЕН (как просили)
TOKEN = "vk1.a.Mo4rrGfnMmnm2_m0j0UCpuHWmbAIT93kHLCedydH12DcxR_NSQEW1Khknd4DgrBSXGEOLrn2pZPpAlPdZSzxR3mfTS5TqJCFifLOU2L2dUToc4ohDUVOM0x_BAq1PGJlq-9O9m3TpMwVtgafvrWCAxhhjy_T5bmGbupK73MAJNgH86EihQaQRVC9C_24sq5t_ua1FArwle8kiHLClBz4_Q"

# подключение к ВК
vk_session = vk_api.VkApi(token=TOKEN)
longpoll = VkLongPoll(vk_session)
vk = vk_session.get_api()

def send_message(user_id, text):
    vk.messages.send(
        user_id=user_id,
        message=text,
        random_id=0
    )

print("✅ Бот запущен и слушает сообщения...")

# цикл ожидания сообщений
for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me:
        msg = event.text.lower()
        user_id = event.user_id

        print(f"Сообщение от {{user_id}}: {{msg}}")

        if msg == "привет":
            send_message(user_id, "Привет! Я твой бот 🤖")
        elif msg == "тест":
            send_message(user_id, "Бот работает нормально ✅")
        else:
            send_message(user_id, f"Ты написал: {{msg}}")
