# дан список пользователей поставивших лайк на публикацию. Необходимо вывести условный список 
# likes = ["Vasya", "Petya", "Egor"] и т.д. в формате
# Vasya liked this video
# Vasya and Petya liked this video
# Vasya, Petya and Egor liked this video
# Vasya, Petya and 2(ну или сколько там в списке будет) others liked this video

likes = input("Введите имена через пробел: ").split()
others_count = len(likes) - 2

if len(likes) == 0:
    print("no one liked this video")
elif len(likes) == 1:
    print(likes[0] + " liked this video")
elif len(likes) == 2:
    print(likes[0] + " and " + likes[1] + " liked this video")
elif len(likes) == 3:
    print(likes[0] + ", " + likes[1] + " and " + likes[2] + " liked this video")
else:
    print(likes[0] + ", " + likes[1] + " and " + str(others_count) + " others liked this video")
