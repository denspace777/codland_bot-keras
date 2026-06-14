import random, requests
from keras.models import load_model  # TensorFlow is required for Keras to work
from PIL import Image, ImageOps  # Install pillow instead of PIL
import numpy as np

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

#def gen_num(num1,num2):
    if num1 > num2:
        number = random.randint(num2,num1)
    else:
        number = random.randint(num1,num2)
    return number

def gen_rnd_smile():
    smile = ''
    body = [[ '(' , ')' ],[ '[' , ']' ],[ '{' , '}' ]]
    eyes = [ '^' , '*' , '-' , 'u' , "'"]
    mouth = [ '_' , 'o' , 'w' , 'O']
    body_rnd = random.randint(0,len(body)-1)
    eyes_rnd = random.randint(0,len(eyes)-1)
    mouth_rnd = random.randint(0,len(mouth)-1)
    smile += body[body_rnd][0]
    smile += eyes[eyes_rnd]
    smile += mouth[mouth_rnd]
    smile += eyes[eyes_rnd]
    smile += body[body_rnd][1]

    return smile

def get_duck_image_url():    
        url = 'https://random-d.uk/api/random'
        res = requests.get(url)
        data = res.json()
        return data['url']

def get_class(model_path,labels_path,image_path)
    
    # Disable scientific notation for clarity
    np.set_printoptions(suppress=True)

    # Load the model
    model = load_model(model_path, compile=False)

    # Load the labels
    class_names = open(labels_path, r).readlines()

    # Create the array of the right shape to feed into the keras model
    # The 'length' or number of images you can put into the array is
    # determined by the first position in the shape tuple, in this case 1
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

    # Replace this with the path to your image
    image = Image.open(image_path).convert(RGB)

    # resizing the image to be at least 224x224 and then cropping from the center
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # turn the image into a numpy array
    image_array = np.asarray(image)

    # Normalize the image
    normalized_image_array = (image_array.astype(np.float32)  127.5) - 1

    # Load the image into the array
    data[0] = normalized_image_array

    # Predicts the model
    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index]

    Interesting_cookie = {
    "0 сахарное": [
        "Появилось в VII веке в Персии, как только люди научились очищать сахар — до этого сладости делали только на меду.",
        "В викторианской Англии считалось символом роскоши и подавалось исключительно в богатых домах, тогда как беднякам доставалась лишь пресная выпечка.",
        "Только этот тип теста благодаря пластичности позволяет выбивать на печенье детальные барельефы, пейзажи и сложные рельефные гербы."
    ],
    "1 сухое": [
        "Самый известный представитель этого вида — печенье «Мария» — было создано в 1874 году в Лондоне в честь свадьбы великой княжны Марии Александровны и британского принца Альфреда.",
        "Для достижения фирменной текстуры огромные пласты теста складывают друг на друга ровно 8 раз перед тем, как отправить под пресс.",
        "За счет экстремально низкого содержания жиров и влаги оно набухает в чае в 3 раза медленнее, чем сахарное, не превращаясь сразу в кашицу."
    ],
    "2 сдобное": [
        "Песочное сдобное печенье было любимым десертом императрицы Екатерины II, которая требовала подавать его каждое утро в постель вместе с невероятно крепким кофе.",
        "В некоторых рецептах количество жира и сахара превышает массу муки, что приближает его состав к полноценному крему для тортов.",
        "Именно случайный эксперимент со сдобным тестом в американской гостинице Toll House привел к созданию культового печенья с кусочками шоколада."
    ],
    "3 овсяное": [
        "Родилось в Шотландии из-за сурового климата: пшеница там росла плохо, а овес — в изобилии. Первые лепешки выпекали прямо на раскаленных в костре камнях.",
        "Шотландские воины брали мешочки с овсяной мукой в походы, чтобы прямо на поле боя смешивать ее с водой и быстро жарить на своих щитах над огнем.",
        "Добавление в состав яблочного пюре или патоки — это не просто каприз кондитеров, а единственный способ сохранить овсяную выпечку мягкой дольше трех дней."
    ],
    "4 галеты": [
        "Это прямой потомок «морских сухарей» эпохи Колумба. Они запекались по 4 раза, чтобы удалить абсолютно всю влагу и не плесневеть в трюмах годами.",
        "В XIX веке галеты были настолько твердыми, что американские солдаты в шутку называли их «листами железа» и перед едой размягчали обухом топора.",
        "Идеально подходят для космического питания, так как современная рецептура минимизирует крошение, которое смертельно опасно для приборов МКС в невесомости."
    ],
    "5 крекеры": [
        "Получили имя благодаря пекарю Джозии Бенту, который в 1801 году передержал печенье в печи и услышал характерный треск (crack), означавший идеальную хрусткость.",
        "Дырочки на крекере — это строгий инженерный расчет: без них испаряющийся пар превратил бы плоскую галету в надутый полый шар.",
        "Количество дырочек строго регламентировано. Если их сделать слишком мало, крекер вздуется, а если слишком много — испарится вся влага и он станет каменным."
        ]
    }

    try:
        return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie[class_name])}'
    except Exception:
        return  'ошибка, попробуйте ещё раз'
    

    # if class_name[0] == "0":
    #     return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie["0 сахарное"])}'
    # if class_name[0] == "1":
    #     return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie["1 сухое"])}'
    # if class_name[0] == "2":
    #     return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie["2 овсяное"])}'
    # if class_name[0] == "3":
    #     return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie["3 сахарное"])}'
    # if class_name[0] == "4":
    #     return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie["4 галеты"])}'
    # if class_name[0] == "5":
    #     return  f'Это печенье:{class_name}, а вот интересный факт о нём:{random.choice(Interesting_cookie["5 крекеры"])}'
    # else:
    #     return "О нет у нас технические шоколадки! :("